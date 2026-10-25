from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.guest_tools_update_type_0_phase import GuestToolsUpdateType0Phase
from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestToolsUpdateType0")


@_attrs_define
class GuestToolsUpdateType0:
    """The node's update of the tools to its build in this run of the VM. Null when none ran, or once the tools run the new
    build.

        Attributes:
            build (int | Unset): The build the tools are being updated to.
            error (str | Unset): Why it failed or was rolled back. Empty while it runs.
            phase (GuestToolsUpdateType0Phase | Unset): offered, downloading and installing while the update runs, failed or
                rolled_back once it did not go through (the tools keep their build). An update that went through leaves none.
            since (None | str | Unset): When the update entered its phase. Null when its node did not say.
    """

    build: int | Unset = UNSET
    error: str | Unset = UNSET
    phase: GuestToolsUpdateType0Phase | Unset = UNSET
    since: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build = self.build

        error = self.error

        phase: str | Unset = UNSET
        if not isinstance(self.phase, Unset):
            phase = self.phase.value

        since: None | str | Unset
        if isinstance(self.since, Unset):
            since = UNSET
        else:
            since = self.since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if build is not UNSET:
            field_dict["build"] = build
        if error is not UNSET:
            field_dict["error"] = error
        if phase is not UNSET:
            field_dict["phase"] = phase
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build = d.pop("build", UNSET)

        error = d.pop("error", UNSET)

        _phase = d.pop("phase", UNSET)
        phase: GuestToolsUpdateType0Phase | Unset
        if isinstance(_phase, Unset):
            phase = UNSET
        else:
            phase = GuestToolsUpdateType0Phase(_phase)

        def _parse_since(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        since = _parse_since(d.pop("since", UNSET))

        guest_tools_update_type_0 = cls(
            build=build,
            error=error,
            phase=phase,
            since=since,
        )

        guest_tools_update_type_0.additional_properties = d
        return guest_tools_update_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
