"""License keys resource (access to the Premium SDKs)."""

from __future__ import annotations

from typing import List, Union

from .._types import NOT_GIVEN, NotGiven
from ..models import LicenseKey
from ._base import BaseResource, build_body


class LicenseKeysResource(BaseResource):
    def _base(self, organization_id: str) -> str:
        return f"/v1/organizations/{organization_id}/license-keys"

    def create(self, organization_id: str, *, name: str) -> LicenseKey:
        """Create a license key."""
        body = build_body({"name": name})
        return self._request_model("POST", self._base(organization_id), LicenseKey, json=body)

    def list(self, organization_id: str) -> List[LicenseKey]:
        """List all license keys of an organization."""
        return self._list_page(self._base(organization_id), LicenseKey)

    def get(self, organization_id: str, license_key_id: str) -> LicenseKey:
        """Retrieve a license key by id."""
        return self._request_model(
            "GET", f"{self._base(organization_id)}/{license_key_id}", LicenseKey
        )

    def update(
        self,
        organization_id: str,
        license_key_id: str,
        *,
        name: Union[str, NotGiven] = NOT_GIVEN,
    ) -> LicenseKey:
        """Update a license key."""
        body = build_body({"name": name})
        return self._request_model(
            "PATCH", f"{self._base(organization_id)}/{license_key_id}", LicenseKey, json=body
        )

    def delete(self, organization_id: str, license_key_id: str) -> None:
        """Delete a license key."""
        self._request_none("DELETE", f"{self._base(organization_id)}/{license_key_id}")

    def rotate(self, organization_id: str, license_key_id: str) -> LicenseKey:
        """Rotate a license key. The previous key is invalidated immediately."""
        return self._request_model(
            "POST", f"{self._base(organization_id)}/{license_key_id}/rotate", LicenseKey
        )
