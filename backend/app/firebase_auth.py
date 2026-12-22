
import json
import os
from functools import lru_cache

import firebase_admin
from firebase_admin import auth, credentials

from dotenv import load_dotenv
from fastapi import HTTPException, Depends
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials,
)

load_dotenv()

security = HTTPBearer(auto_error=False)


@lru_cache(maxsize=1)
def initialize_firebase():
    project_id = os.getenv("FIREBASE_PROJECT_ID")
    credential_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    credential_json = os.getenv("FIREBASE_CREDENTIALS_JSON")

    if not project_id:
        raise RuntimeError("FIREBASE_PROJECT_ID is missing.")

    try:
        return firebase_admin.get_app()
    except ValueError:
        pass

    if credential_json:
        credential = credentials.Certificate(
            json.loads(credential_json)
        )
    elif credential_path and os.path.isfile(credential_path):
        credential = credentials.Certificate(credential_path)
    else:
        raise RuntimeError("Firebase credentials not configured.")

    return firebase_admin.initialize_app(
        credential,
        {"projectId": project_id},
    )


def get_current_user(
    authorization: HTTPAuthorizationCredentials | None = Depends(security),
):
    if authorization is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        app = initialize_firebase()

        decoded_token = auth.verify_id_token(
            authorization.credentials,
            app=app,
            check_revoked=True,
        )

        return {
            "uid": decoded_token["uid"],
            "email": decoded_token.get("email"),
            "name": decoded_token.get("name"),
            "email_verified": decoded_token.get(
                "email_verified", False
            ),
        }

    except (
        auth.InvalidIdTokenError,
        auth.ExpiredIdTokenError,
        auth.RevokedIdTokenError,
        auth.UserDisabledError,
        auth.UserNotFoundError,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired authentication.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Authentication service unavailable.",
        )
