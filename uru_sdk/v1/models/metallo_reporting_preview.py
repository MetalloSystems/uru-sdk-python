from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metallo_reporting_request_type_0 import MetalloReportingRequestType0


T = TypeVar("T", bound="MetalloReportingPreview")


@_attrs_define
class MetalloReportingPreview:
    """
    Attributes:
        crashes (MetalloReportingRequestType0 | None | Unset): The usage report, its figures as they stand now.
        crashes_waiting (int | Unset): How many crash records are due in all. A pass sends every one, at most 16 to a
            request, so crashes is only the first of those requests.
        enabled (bool | Unset): Whether reporting is on. Off, the preview is what turning it on now would send: the
            usage as it stands, and no crash, since a crash stored before reporting is turned on is never sent.
        usage (MetalloReportingRequestType0 | None | Unset): The usage report, its figures as they stand now.
        usage_due_at (str | Unset): When the next usage report goes, at the earliest. Absent while reporting is off.
        would_send (bool | Unset): True when a pass would send these now: reporting is on and a license is installed.
    """

    crashes: MetalloReportingRequestType0 | None | Unset = UNSET
    crashes_waiting: int | Unset = UNSET
    enabled: bool | Unset = UNSET
    usage: MetalloReportingRequestType0 | None | Unset = UNSET
    usage_due_at: str | Unset = UNSET
    would_send: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.metallo_reporting_request_type_0 import MetalloReportingRequestType0

        crashes: dict[str, Any] | None | Unset
        if isinstance(self.crashes, Unset):
            crashes = UNSET
        elif isinstance(self.crashes, MetalloReportingRequestType0):
            crashes = self.crashes.to_dict()
        else:
            crashes = self.crashes

        crashes_waiting = self.crashes_waiting

        enabled = self.enabled

        usage: dict[str, Any] | None | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        elif isinstance(self.usage, MetalloReportingRequestType0):
            usage = self.usage.to_dict()
        else:
            usage = self.usage

        usage_due_at = self.usage_due_at

        would_send = self.would_send

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if crashes is not UNSET:
            field_dict["crashes"] = crashes
        if crashes_waiting is not UNSET:
            field_dict["crashes_waiting"] = crashes_waiting
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if usage is not UNSET:
            field_dict["usage"] = usage
        if usage_due_at is not UNSET:
            field_dict["usage_due_at"] = usage_due_at
        if would_send is not UNSET:
            field_dict["would_send"] = would_send

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metallo_reporting_request_type_0 import MetalloReportingRequestType0

        d = dict(src_dict)

        def _parse_crashes(data: object) -> MetalloReportingRequestType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metallo_reporting_request_type_0 = MetalloReportingRequestType0.from_dict(data)

                return componentsschemas_metallo_reporting_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MetalloReportingRequestType0 | None | Unset, data)

        crashes = _parse_crashes(d.pop("crashes", UNSET))

        crashes_waiting = d.pop("crashes_waiting", UNSET)

        enabled = d.pop("enabled", UNSET)

        def _parse_usage(data: object) -> MetalloReportingRequestType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metallo_reporting_request_type_0 = MetalloReportingRequestType0.from_dict(data)

                return componentsschemas_metallo_reporting_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MetalloReportingRequestType0 | None | Unset, data)

        usage = _parse_usage(d.pop("usage", UNSET))

        usage_due_at = d.pop("usage_due_at", UNSET)

        would_send = d.pop("would_send", UNSET)

        metallo_reporting_preview = cls(
            crashes=crashes,
            crashes_waiting=crashes_waiting,
            enabled=enabled,
            usage=usage,
            usage_due_at=usage_due_at,
            would_send=would_send,
        )

        metallo_reporting_preview.additional_properties = d
        return metallo_reporting_preview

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
