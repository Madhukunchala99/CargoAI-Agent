
import { useEffect, useState } from "react";
import { api } from "./api";
import "./user-management.css";

type Role = "admin" | "manager" | "analyst" | "viewer";

type UserRecord = {
    uid: string;
    email: string | null;
    name: string | null;
    role: Role;
    created_at: string;
    last_login: string | null;
};

type AuditRecord = {
    id: string;
    actor_uid: string;
    target_uid: string;
    actor_email: string;
    target_email: string;
    old_role: Role;
    new_role: Role;
    reason: string;
    created_at: string;
};

type Props = {
    currentUid: string;
};

const ROLES: Role[] = [
    "admin",
    "manager",
    "analyst",
    "viewer"
];

function formatDate(value: string | null) {
    if (!value) return "Not available";

    const date = new Date(value);

    return Number.isNaN(date.getTime())
        ? value
        : date.toLocaleString();
}

export default function UserManagement({
    currentUid
}: Props) {

    const [users, setUsers] = useState<UserRecord[]>([]);
    const [audit, setAudit] = useState<AuditRecord[]>([]);

    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);

    const [search, setSearch] = useState("");
    const [filter, setFilter] = useState("all");

    const [tab, setTab] = useState<"users" | "audit">(
        "users"
    );

    const [selected, setSelected] =
        useState<UserRecord | null>(null);

    const [newRole, setNewRole] =
        useState<Role>("viewer");

    const [reason, setReason] = useState("");

    const [error, setError] = useState("");
    const [success, setSuccess] = useState("");

    async function loadData() {

        setLoading(true);
        setError("");

        try {

            const [userData, auditData] =
                await Promise.all([
                    api<UserRecord[]>("/admin/users"),
                    api<AuditRecord[]>("/admin/audit")
                ]);

            setUsers(userData);
            setAudit(auditData);

        } catch (err) {

            setUsers([]);
            setAudit([]);

            setError(
                err instanceof Error
                    ? err.message
                    : "Unable to load user management."
            );

        } finally {

            setLoading(false);
        }
    }

    useEffect(() => {
        void loadData();
    }, [currentUid]);

    const filteredUsers = users.filter(user => {

        const query = search.trim().toLowerCase();

        const matchesSearch =
            (user.email || "").toLowerCase().includes(query)
            || (user.name || "").toLowerCase().includes(query);

        const matchesRole =
            filter === "all" || user.role === filter;

        return matchesSearch && matchesRole;
    });

    function openRoleEditor(user: UserRecord) {

        if (user.uid === currentUid) return;

        setSelected(user);
        setNewRole(user.role);
        setReason("");
        setError("");
        setSuccess("");
    }

    function closeRoleEditor() {

        if (saving) return;

        setSelected(null);
        setReason("");
    }

    async function saveRole() {

        if (!selected || saving) return;

        if (selected.uid === currentUid) {
            setError("You cannot change your own role.");
            return;
        }

        if (newRole === selected.role) {
            setError("Select a different role.");
            return;
        }

        if (reason.trim().length < 3) {
            setError("Please provide a valid reason.");
            return;
        }

        setSaving(true);
        setError("");
        setSuccess("");

        try {

            await api(
                `/admin/users/${encodeURIComponent(
                    selected.uid
                )}/role`,
                {
                    method: "PATCH",
                    body: JSON.stringify({
                        role: newRole,
                        reason: reason.trim()
                    })
                }
            );

            setSuccess(
                `Role updated successfully for ${
                    selected.email || selected.uid
                }.`
            );

            setSelected(null);
            setReason("");

            await loadData();

        } catch (err) {

            setError(
                err instanceof Error
                    ? err.message
                    : "Unable to update user role."
            );

        } finally {

            setSaving(false);
        }
    }

    return (

        <section className="um-page">

            <div className="um-header">

                <div>
                    <h1>User Management</h1>

                    <p>
                        Manage access permissions and
                        monitor administrative activity.
                    </p>
                </div>

                <button
                    className="um-button um-secondary"
                    onClick={() => void loadData()}
                    disabled={loading || saving}
                >
                    Refresh
                </button>

            </div>

            <div className="um-stats">

                <div className="um-stat">
                    <span>Total Users</span>
                    <strong>{users.length}</strong>
                </div>

                {ROLES.map(role => (

                    <div
                        className="um-stat"
                        key={role}
                    >
                        <span>
                            {role.charAt(0).toUpperCase()
                                + role.slice(1)}s
                        </span>

                        <strong>
                            {
                                users.filter(
                                    user => user.role === role
                                ).length
                            }
                        </strong>
                    </div>

                ))}

            </div>

            <div className="um-tabs">

                <button
                    className={
                        tab === "users" ? "active" : ""
                    }
                    onClick={() => setTab("users")}
                >
                    Registered Users
                </button>

                <button
                    className={
                        tab === "audit" ? "active" : ""
                    }
                    onClick={() => setTab("audit")}
                >
                    Role Change History
                </button>

            </div>

            {error && (
                <div
                    className="um-error"
                    role="alert"
                >
                    {error}
                </div>
            )}

            {success && (
                <div
                    className="um-success"
                    role="status"
                >
                    {success}
                </div>
            )}

            {loading ? (

                <div className="um-empty">
                    Loading user management...
                </div>

            ) : tab === "users" ? (

                <>

                    <div className="um-toolbar">

                        <input
                            type="search"
                            placeholder="Search by name or email..."
                            aria-label="Search users"
                            value={search}
                            onChange={event =>
                                setSearch(event.target.value)
                            }
                        />

                        <select
                            aria-label="Filter by role"
                            value={filter}
                            onChange={event =>
                                setFilter(event.target.value)
                            }
                        >

                            <option value="all">
                                All Roles
                            </option>

                            {ROLES.map(role => (
                                <option
                                    key={role}
                                    value={role}
                                >
                                    {(role === "viewer" ? "BLOCKED" : role.toUpperCase())}
                                </option>
                            ))}

                        </select>

                    </div>

                    <div className="um-table-wrap">

                        <table className="um-table">

                            <thead>
                                <tr>
                                    <th>User</th>
                                    <th>Role</th>
                                    <th>Registered</th>
                                    <th>Last Login</th>
                                    <th>Action</th>
                                </tr>
                            </thead>

                            <tbody>

                                {filteredUsers.map(user => (

                                    <tr key={user.uid}>

                                        <td>
                                            <strong>
                                                {user.name || "User"}
                                            </strong>

                                            <small>
                                                {user.email || "No email"}
                                            </small>

                                            {user.uid === currentUid && (
                                                <small>
                                                    Current account
                                                </small>
                                            )}
                                        </td>

                                        <td>
                                            <span
                                                className={
                                                    `um-role um-${user.role}`
                                                }
                                            >
                                                {(user.role === "viewer" ? "BLOCKED" : user.role.toUpperCase())}
                                            </span>
                                        </td>

                                        <td>
                                            {formatDate(user.created_at)}
                                        </td>

                                        <td>
                                            {formatDate(user.last_login)}
                                        </td>

                                        <td>

                                            <button
                                                className="um-button"
                                                disabled={
                                                    user.uid === currentUid
                                                    || saving
                                                }
                                                onClick={() =>
                                                    openRoleEditor(user)
                                                }
                                            >
                                                {
                                                    user.uid === currentUid
                                                        ? "Protected"
                                                        : "Change Role"
                                                }
                                            </button>

                                        </td>

                                    </tr>

                                ))}

                            </tbody>

                        </table>

                        {filteredUsers.length === 0 && (
                            <div className="um-empty">
                                No matching users found.
                            </div>
                        )}

                    </div>

                </>

            ) : (

                <div className="um-table-wrap">

                    <table className="um-table">

                        <thead>
                            <tr>
                                <th>Changed By</th>
                                <th>Target User</th>
                                <th>Previous Role</th>
                                <th>New Role</th>
                                <th>Reason</th>
                                <th>Date</th>
                            </tr>
                        </thead>

                        <tbody>

                            {audit.map(record => (

                                <tr key={record.id}>

                                    <td>
                                        {record.actor_email
                                            || record.actor_uid}
                                    </td>

                                    <td>
                                        {record.target_email
                                            || record.target_uid}
                                    </td>

                                    <td>
                                        <span className={
                                            `um-role um-${record.old_role}`
                                        }>
                                            {(record.old_role === "viewer" ? "BLOCKED" : record.old_role.toUpperCase())}
                                        </span>
                                    </td>

                                    <td>
                                        <span className={
                                            `um-role um-${record.new_role}`
                                        }>
                                            {(record.new_role === "viewer" ? "BLOCKED" : record.new_role.toUpperCase())}
                                        </span>
                                    </td>

                                    <td>{record.reason}</td>

                                    <td>
                                        {formatDate(record.created_at)}
                                    </td>

                                </tr>

                            ))}

                        </tbody>

                    </table>

                    {audit.length === 0 && (
                        <div className="um-empty">
                            No role changes recorded yet.
                        </div>
                    )}

                </div>

            )}

            {selected && (

                <div className="um-modal-overlay">

                    <div
                        className="um-modal"
                        role="dialog"
                        aria-modal="true"
                        aria-labelledby="um-modal-title"
                    >

                        <h2 id="um-modal-title">
                            Change User Role
                        </h2>

                        <p>
                            {selected.email || selected.name}
                        </p>

                        <label>Current Role</label>

                        <span className={
                            `um-role um-${selected.role}`
                        }>
                            {(selected.role === "viewer" ? "BLOCKED" : selected.role.toUpperCase())}
                        </span>

                        <label htmlFor="um-new-role">
                            New Role
                        </label>

                        <select
                            id="um-new-role"
                            value={newRole}
                            disabled={saving}
                            onChange={event =>
                                setNewRole(
                                    event.target.value as Role
                                )
                            }
                        >

                            {ROLES.map(role => (

                                <option
                                    key={role}
                                    value={role}
                                >
                                    {(role === "viewer" ? "BLOCKED" : role.toUpperCase())}
                                </option>

                            ))}

                        </select>

                        <label htmlFor="um-reason">
                            Reason for Role Change
                        </label>

                        <textarea
                            id="um-reason"
                            placeholder="Explain why this permission change is required..."
                            value={reason}
                            maxLength={1000}
                            disabled={saving}
                            onChange={event =>
                                setReason(event.target.value)
                            }
                        />

                        <small>
                            {reason.length}/1000 characters
                        </small>

                        <div className="um-warning">
                            Changing a role modifies the
                            user's access permissions.
                            This action will be recorded
                            in the audit history.
                        </div>

                        {error && (
                            <div className="um-error">
                                {error}
                            </div>
                        )}

                        <div className="um-modal-actions">

                            <button
                                className="um-button um-secondary"
                                disabled={saving}
                                onClick={closeRoleEditor}
                            >
                                Cancel
                            </button>

                            <button
                                className="um-button"
                                disabled={
                                    saving
                                    || newRole === selected.role
                                    || reason.trim().length < 3
                                }
                                onClick={() => void saveRole()}
                            >
                                {
                                    saving
                                        ? "Updating..."
                                        : "Confirm Role Change"
                                }
                            </button>

                        </div>

                    </div>

                </div>

            )}

        </section>
    );
}
