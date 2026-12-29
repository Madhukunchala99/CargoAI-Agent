import { auth } from "./firebase";

const sessionPromises = new Map<string, Promise<string>>();

async function getIdentity() {
  const user = auth.currentUser;

  if (!user) {
    throw Error("Please sign in to Cargo AI.");
  }

  const token = await user.getIdToken();

  return {
    uid: user.uid,
    token,
    sessionKey: `cargo-v2-session-${user.uid}`,
  };
}

async function initSession(
  identity: Awaited<ReturnType<typeof getIdentity>>
): Promise<string> {
  const { uid, token, sessionKey } = identity;

  const existing = sessionStorage.getItem(sessionKey);

  if (existing) return existing;

  let pending = sessionPromises.get(uid);

  if (!pending) {
    pending = fetch("/api/session", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
    })
      .then(async (r) => {
        if (!r.ok) {
          const error = await r.json().catch(() => ({
            detail: "Unable to connect to Cargo AI",
          }));

          throw Error(
            typeof error.detail === "string"
              ? error.detail
              : JSON.stringify(error.detail)
          );
        }

        const data = await r.json();

        sessionStorage.setItem(sessionKey, data.session_id);

        return data.session_id as string;
      })
      .finally(() => {
        sessionPromises.delete(uid);
      });

    sessionPromises.set(uid, pending);
  }

  return pending;
}

async function authenticatedHeaders(
  initialHeaders?: HeadersInit
) {
  const identity = await getIdentity();
  const session = await initSession(identity);

  if (auth.currentUser?.uid !== identity.uid) {
    throw Error("Account changed. Please try again.");
  }

  const headers = new Headers(initialHeaders);

  headers.set("Content-Type", "application/json");
  headers.set("X-Session-ID", session);
  headers.set("Authorization", `Bearer ${identity.token}`);

  return {
    headers,
    sessionKey: identity.sessionKey,
  };
}

async function handleError(
  response: Response,
  sessionKey: string
) {
  if (response.status === 401) {
    sessionStorage.removeItem(sessionKey);

    throw Error(
      "Authentication or session expired. Please try again or sign in again."
    );
  }

  let detail;

  try {
    detail = (await response.json()).detail;
  } catch {
    detail = response.statusText;
  }

  throw Error(
    typeof detail === "string"
      ? detail
      : JSON.stringify(detail)
  );
}

export async function api<T>(
  path: string,
  init: RequestInit = {}
): Promise<T> {
  const { headers, sessionKey } =
    await authenticatedHeaders(init.headers);

  const response = await fetch("/api" + path, {
    ...init,
    headers,
  });

  if (!response.ok) {
    await handleError(response, sessionKey);
  }

  return response.json();
}

export async function stream(
  path: string,
  payload: unknown,
  onEvent: (event: string, data: any) => void
) {
  const { headers, sessionKey } =
    await authenticatedHeaders();

  const response = await fetch("/api" + path, {
    method: "POST",
    headers,
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    await handleError(response, sessionKey);
  }

  const reader = response.body?.getReader();

  if (!reader) {
    throw Error("No response stream");
  }

  const decoder = new TextDecoder();

  let buffer = "";
  let terminal = false;

  try {
    while (true) {
      const { done, value } = await reader.read();

      if (done) break;

      buffer += decoder.decode(value, {
        stream: true,
      });

      let index: number;

      while ((index = buffer.indexOf("\n\n")) >= 0) {
        const block = buffer.slice(0, index);

        buffer = buffer.slice(index + 2);

        const event =
          block
            .split("\n")
            .find((x) => x.startsWith("event: "))
            ?.slice(7) || "message";

        const data = block
          .split("\n")
          .find((x) => x.startsWith("data: "))
          ?.slice(6);

        if (data) {
          onEvent(event, JSON.parse(data));

          if (event === "result" || event === "error") {
            terminal = true;
          }
        }
      }
    }
  } finally {
    reader.releaseLock();
  }

  if (!terminal) {
    throw Error(
      "Connection interrupted. Check Investigations to resume."
    );
  }
}

export function download(text: string, name: string) {
  const url = URL.createObjectURL(
    new Blob([text], {
      type: "text/markdown",
    })
  );

  const anchor = document.createElement("a");

  anchor.href = url;
  anchor.download = name;
  anchor.click();

  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
export async function endAccess() {
  const user=auth.currentUser;
  if(!user)return;
  const key='cargo-v2-session-'+user.uid;
  const session=sessionStorage.getItem(key);
  try { if(session) await fetch('/api/logout',{method:'POST',headers:{Authorization:'Bearer '+await user.getIdToken(),'X-Session-ID':session}}); }
  finally { sessionStorage.removeItem(key); }
}
export async function downloadFile(path:string,name:string) {
  const {headers,sessionKey}=await authenticatedHeaders();
  const r=await fetch('/api'+path,{headers});
  if(!r.ok) await handleError(r,sessionKey);
  const url=URL.createObjectURL(await r.blob());
  const a=document.createElement('a'); a.href=url;a.download=name;a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}
export async function signOutWorkspace() {
  const {signOut}=await import('firebase/auth');
  try { await endAccess(); } finally { await signOut(auth); }
}

/** Wait only for backend readiness; never repeat a chat or approval POST. */
export async function waitForBackend(onAttempt: (attempt: number) => void, signal?: AbortSignal) {
  const start = Date.now();
  let attempt = 0;
  while (Date.now() - start < 60000) {
    if (signal?.aborted) throw Error("Connection check cancelled.");
    onAttempt(++attempt);
    const controller = new AbortController();
    const timeout = window.setTimeout(() => controller.abort(), Math.min(12000, 60000 - (Date.now() - start)));
    const abort = () => controller.abort();
    signal?.addEventListener("abort", abort, { once: true });
    try {
      const response = await fetch("/api/health", { cache: "no-store", signal: controller.signal });
      if (response.ok) {
        const result = await response.json().catch(() => null);
        if (result?.database === true) return;
        if (!result || typeof result.database !== "boolean") {
          throw Error("Backend route is not configured correctly.");
        }
      } else if (![408, 429, 500, 502, 503, 504].includes(response.status)) {
        throw Error("Backend health check failed (HTTP " + response.status + ").");
      }
    } catch (e) {
      if (signal?.aborted) throw Error("Connection check cancelled.");
      if (!(e instanceof TypeError) && !(e instanceof DOMException && e.name === "AbortError")) throw e;
    } finally {
      clearTimeout(timeout);
      signal?.removeEventListener("abort", abort);
    }
    await new Promise(resolve => setTimeout(resolve, 2500));
  }
  throw Error("Cargo AI is still starting or the database is unavailable. Please check access again in a moment.");
}
