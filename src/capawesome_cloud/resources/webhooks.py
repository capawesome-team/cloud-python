"""Webhooks resource and webhook deliveries."""

from __future__ import annotations

from typing import List, Optional, Sequence, Union

from .._http import HttpClient
from .._types import NOT_GIVEN, NotGiven
from ..models import AppWebhook, AppWebhookDelivery
from ..pagination import DEFAULT_PAGE_SIZE, Paginator
from ._base import BaseResource, build_body, build_params


class WebhooksResource(BaseResource):
    def __init__(self, http: HttpClient) -> None:
        super().__init__(http)
        self.deliveries = WebhookDeliveriesResource(http)

    def _base(self, app_id: str) -> str:
        return f"/v1/apps/{app_id}/webhooks"

    def create(
        self,
        app_id: str,
        *,
        name: str,
        url: str,
        events: Sequence[str],
        format: Union[str, NotGiven] = NOT_GIVEN,
        signing_secret: Union[str, NotGiven] = NOT_GIVEN,
    ) -> AppWebhook:
        """Create a webhook. ``format`` is one of ``raw``, ``discord``, ``slack``, ``teams``."""
        body = build_body(
            {
                "name": name,
                "url": url,
                "events": list(events),
                "format": format,
                "signingSecret": signing_secret,
            }
        )
        return self._request_model("POST", self._base(app_id), AppWebhook, json=body)

    def list(
        self,
        app_id: str,
        *,
        query: Optional[str] = None,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> Paginator[AppWebhook]:
        """Iterate over all webhooks of an app."""
        params = build_params({"query": query})
        return self._paginate(self._base(app_id), AppWebhook, params=params, page_size=page_size)

    def list_page(
        self,
        app_id: str,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        query: Optional[str] = None,
    ) -> List[AppWebhook]:
        """Fetch a single page of webhooks."""
        params = build_params({"limit": limit, "offset": offset, "query": query})
        return self._list_page(self._base(app_id), AppWebhook, params=params)

    def get(self, app_id: str, webhook_id: str) -> AppWebhook:
        """Retrieve a webhook by id."""
        return self._request_model("GET", f"{self._base(app_id)}/{webhook_id}", AppWebhook)

    def update(
        self,
        app_id: str,
        webhook_id: str,
        *,
        name: Union[str, NotGiven] = NOT_GIVEN,
        url: Union[str, NotGiven] = NOT_GIVEN,
        events: Union[Sequence[str], NotGiven] = NOT_GIVEN,
        signing_secret: Union[str, None, NotGiven] = NOT_GIVEN,
    ) -> None:
        """Update a webhook. Pass ``signing_secret=None`` to remove the signing secret."""
        body = build_body(
            {
                "name": name,
                "url": url,
                "events": list(events) if not isinstance(events, NotGiven) else events,
                "signingSecret": signing_secret,
            }
        )
        self._request_none("PATCH", f"{self._base(app_id)}/{webhook_id}", json=body)

    def delete(self, app_id: str, webhook_id: str) -> None:
        """Delete a webhook."""
        self._request_none("DELETE", f"{self._base(app_id)}/{webhook_id}")

    def enable(self, app_id: str, webhook_id: str) -> None:
        """Enable a webhook."""
        self._request_none("POST", f"{self._base(app_id)}/{webhook_id}/enable")

    def disable(self, app_id: str, webhook_id: str) -> None:
        """Disable a webhook."""
        self._request_none("POST", f"{self._base(app_id)}/{webhook_id}/disable")

    def test(self, app_id: str, webhook_id: str) -> AppWebhookDelivery:
        """Send a test event to a webhook and return its delivery."""
        return self._request_model(
            "POST", f"{self._base(app_id)}/{webhook_id}/test", AppWebhookDelivery
        )


class WebhookDeliveriesResource(BaseResource):
    def _base(self, app_id: str, webhook_id: str) -> str:
        return f"/v1/apps/{app_id}/webhooks/{webhook_id}/deliveries"

    def list(
        self,
        app_id: str,
        webhook_id: str,
        *,
        status: Optional[str] = None,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> Paginator[AppWebhookDelivery]:
        """Iterate over all deliveries of a webhook, newest first.

        ``status`` is one of ``pending``, ``succeeded``, ``failed``.
        """
        params = build_params({"status": status})
        return self._paginate(
            self._base(app_id, webhook_id), AppWebhookDelivery, params=params, page_size=page_size
        )

    def list_page(
        self,
        app_id: str,
        webhook_id: str,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        status: Optional[str] = None,
    ) -> List[AppWebhookDelivery]:
        """Fetch a single page of webhook deliveries."""
        params = build_params({"limit": limit, "offset": offset, "status": status})
        return self._list_page(self._base(app_id, webhook_id), AppWebhookDelivery, params=params)

    def get(self, app_id: str, webhook_id: str, delivery_id: str) -> AppWebhookDelivery:
        """Retrieve a webhook delivery by id."""
        return self._request_model(
            "GET", f"{self._base(app_id, webhook_id)}/{delivery_id}", AppWebhookDelivery
        )

    def resend(self, app_id: str, webhook_id: str, delivery_id: str) -> AppWebhookDelivery:
        """Send a webhook delivery again."""
        return self._request_model(
            "POST", f"{self._base(app_id, webhook_id)}/{delivery_id}/resend", AppWebhookDelivery
        )
