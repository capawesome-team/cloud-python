"""Build presets resource."""

from __future__ import annotations

from typing import List, Optional, Union

from .._types import NOT_GIVEN, NotGiven
from ..models import AppBuildPreset
from ..pagination import DEFAULT_PAGE_SIZE, Paginator
from ._base import BaseResource, build_body, build_params, map_write_fields

_WRITE_FIELDS = {
    "name": "name",
    "git_ref": "gitRef",
    "build_type": "buildType",
    "build_stack": "buildStack",
    "app_certificate_id": "appCertificateId",
    "app_certificate_name": "appCertificateName",
    "app_channel_ids": "appChannelIds",
    "app_channel_names": "appChannelNames",
    "app_configuration_id": "appConfigurationId",
    "app_configuration_name": "appConfigurationName",
    "app_destination_id": "appDestinationId",
    "app_destination_name": "appDestinationName",
    "app_environment_id": "appEnvironmentId",
    "app_environment_name": "appEnvironmentName",
}


class BuildPresetsResource(BaseResource):
    def _base(self, app_id: str) -> str:
        return f"/v1/apps/{app_id}/build-presets"

    def create(
        self,
        app_id: str,
        *,
        name: str,
        platform: Union[str, NotGiven] = NOT_GIVEN,
        **fields: object,
    ) -> AppBuildPreset:
        """Create a build preset.

        ``name`` is required and unique per app and platform. ``platform`` is one of
        ``android``, ``ios``, ``web`` and cannot be changed afterwards. It can be left
        out for an app that supports one platform only. Provide further fields by
        their snake_case names (e.g. ``git_ref``, ``build_type``, ``app_channel_ids``).
        Resources can also be referenced by name (e.g. ``app_certificate_name``).
        Ids take precedence.
        """
        fields_body = map_write_fields(
            {"name": name, **fields}, write_fields=_WRITE_FIELDS, resource="build preset"
        )
        body = build_body({"platform": platform, **fields_body})
        return self._request_model("POST", self._base(app_id), AppBuildPreset, json=body)

    def list(
        self,
        app_id: str,
        *,
        name: Optional[str] = None,
        platform: Optional[str] = None,
        query: Optional[str] = None,
        relations: Optional[str] = None,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> Paginator[AppBuildPreset]:
        """Iterate over all build presets of an app."""
        params = build_params(
            {"name": name, "platform": platform, "query": query, "relations": relations}
        )
        return self._paginate(
            self._base(app_id), AppBuildPreset, params=params, page_size=page_size
        )

    def list_page(
        self,
        app_id: str,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        name: Optional[str] = None,
        platform: Optional[str] = None,
        query: Optional[str] = None,
        relations: Optional[str] = None,
    ) -> List[AppBuildPreset]:
        """Fetch a single page of build presets."""
        params = build_params(
            {
                "limit": limit,
                "offset": offset,
                "name": name,
                "platform": platform,
                "query": query,
                "relations": relations,
            }
        )
        return self._list_page(self._base(app_id), AppBuildPreset, params=params)

    def get(
        self, app_id: str, build_preset_id: str, *, relations: Optional[str] = None
    ) -> AppBuildPreset:
        """Retrieve a build preset by id."""
        params = build_params({"relations": relations})
        return self._request_model(
            "GET", f"{self._base(app_id)}/{build_preset_id}", AppBuildPreset, params=params
        )

    def update(self, app_id: str, build_preset_id: str, **fields: object) -> AppBuildPreset:
        """Update a build preset. Provide fields by their snake_case names.

        Omitted fields stay unchanged. Pass ``None`` to clear a field.
        """
        body = map_write_fields(fields, write_fields=_WRITE_FIELDS, resource="build preset")
        return self._request_model(
            "PATCH", f"{self._base(app_id)}/{build_preset_id}", AppBuildPreset, json=body
        )

    def delete(self, app_id: str, build_preset_id: str) -> None:
        """Delete a build preset."""
        self._request_none("DELETE", f"{self._base(app_id)}/{build_preset_id}")
