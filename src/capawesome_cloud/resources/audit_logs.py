"""Audit logs resource."""

from __future__ import annotations

from typing import Any, List, Optional, Sequence, Union

from ..models import AuditLog, AuditLogCount
from ..pagination import DEFAULT_PAGE_SIZE, Paginator
from ._base import BaseResource, build_params, join_values


class AuditLogsResource(BaseResource):
    """Audit logs of an organization.

    ``created_since`` and ``created_until`` take a day as ``YYYY-MM-DD``.
    """

    def _base(self, organization_id: str) -> str:
        return f"/v1/organizations/{organization_id}/audit-logs"

    def list(
        self,
        organization_id: str,
        *,
        actor_type: Optional[str] = None,
        app_id: Optional[str] = None,
        created_since: Optional[str] = None,
        created_until: Optional[str] = None,
        object_id: Optional[str] = None,
        type: Union[str, Sequence[str], None] = None,
        user_id: Optional[str] = None,
        user_query: Optional[str] = None,
        relations: Optional[str] = None,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> Paginator[AuditLog]:
        """Iterate over the audit logs of an organization, newest first.

        The API refuses an offset above 10,000, so the iteration raises an error past that point.
        Use :meth:`export` to get every log.
        """
        filter_params = _build_audit_log_filter_params(
            actor_type=actor_type,
            app_id=app_id,
            created_since=created_since,
            created_until=created_until,
            object_id=object_id,
            type=type,
            user_id=user_id,
            user_query=user_query,
        )
        params = build_params({**filter_params, "relations": relations})
        return self._paginate(
            self._base(organization_id), AuditLog, params=params, page_size=page_size
        )

    def list_page(
        self,
        organization_id: str,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        actor_type: Optional[str] = None,
        app_id: Optional[str] = None,
        created_since: Optional[str] = None,
        created_until: Optional[str] = None,
        object_id: Optional[str] = None,
        type: Union[str, Sequence[str], None] = None,
        user_id: Optional[str] = None,
        user_query: Optional[str] = None,
        relations: Optional[str] = None,
    ) -> List[AuditLog]:
        """Fetch a single page of audit logs."""
        filter_params = _build_audit_log_filter_params(
            actor_type=actor_type,
            app_id=app_id,
            created_since=created_since,
            created_until=created_until,
            object_id=object_id,
            type=type,
            user_id=user_id,
            user_query=user_query,
        )
        params = build_params(
            {"limit": limit, "offset": offset, **filter_params, "relations": relations}
        )
        return self._list_page(self._base(organization_id), AuditLog, params=params)

    def count(
        self,
        organization_id: str,
        *,
        actor_type: Optional[str] = None,
        app_id: Optional[str] = None,
        created_since: Optional[str] = None,
        created_until: Optional[str] = None,
        object_id: Optional[str] = None,
        type: Union[str, Sequence[str], None] = None,
        user_id: Optional[str] = None,
        user_query: Optional[str] = None,
    ) -> AuditLogCount:
        """Count the audit logs of an organization."""
        params = _build_audit_log_filter_params(
            actor_type=actor_type,
            app_id=app_id,
            created_since=created_since,
            created_until=created_until,
            object_id=object_id,
            type=type,
            user_id=user_id,
            user_query=user_query,
        )
        return self._request_model(
            "GET", f"{self._base(organization_id)}/count", AuditLogCount, params=params
        )

    def export(
        self,
        organization_id: str,
        *,
        actor_type: Optional[str] = None,
        app_id: Optional[str] = None,
        created_since: Optional[str] = None,
        created_until: Optional[str] = None,
        object_id: Optional[str] = None,
        type: Union[str, Sequence[str], None] = None,
        user_id: Optional[str] = None,
        user_query: Optional[str] = None,
    ) -> bytes:
        """Download the audit logs of an organization as a CSV file."""
        params = _build_audit_log_filter_params(
            actor_type=actor_type,
            app_id=app_id,
            created_since=created_since,
            created_until=created_until,
            object_id=object_id,
            type=type,
            user_id=user_id,
            user_query=user_query,
        )
        return self._download(f"{self._base(organization_id)}/export", params=params)


def _build_audit_log_filter_params(
    *,
    actor_type: Optional[str],
    app_id: Optional[str],
    created_since: Optional[str],
    created_until: Optional[str],
    object_id: Optional[str],
    type: Union[str, Sequence[str], None],
    user_id: Optional[str],
    user_query: Optional[str],
) -> dict[str, Any]:
    return build_params(
        {
            "actorType": actor_type,
            "appId": app_id,
            "createdSince": created_since,
            "createdUntil": created_until,
            "objectId": object_id,
            "type": join_values(type),
            "userId": user_id,
            "userQuery": user_query,
        }
    )
