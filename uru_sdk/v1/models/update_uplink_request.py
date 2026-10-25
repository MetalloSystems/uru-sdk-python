from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_uplink_request_lacp_rate import UpdateUplinkRequestLacpRate
from ..models.update_uplink_request_teaming_mode import UpdateUplinkRequestTeamingMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateUplinkRequest")


@_attrs_define
class UpdateUplinkRequest:
    """
    Attributes:
        teaming_mode (UpdateUplinkRequestTeamingMode): The new teaming mode: failover (active-backup), load_balance
            (hashes on the source MAC) or lacp (needs a matching switch LAG and at least 2 nics on every node).
        lacp_rate (UpdateUplinkRequestLacpRate | Unset): Slow (the default when empty) or fast. It only matters for
            lacp.
    """

    teaming_mode: UpdateUplinkRequestTeamingMode
    lacp_rate: UpdateUplinkRequestLacpRate | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        teaming_mode = self.teaming_mode.value

        lacp_rate: str | Unset = UNSET
        if not isinstance(self.lacp_rate, Unset):
            lacp_rate = self.lacp_rate.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "teaming_mode": teaming_mode,
            }
        )
        if lacp_rate is not UNSET:
            field_dict["lacp_rate"] = lacp_rate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        teaming_mode = UpdateUplinkRequestTeamingMode(d.pop("teaming_mode"))

        _lacp_rate = d.pop("lacp_rate", UNSET)
        lacp_rate: UpdateUplinkRequestLacpRate | Unset
        if isinstance(_lacp_rate, Unset):
            lacp_rate = UNSET
        else:
            lacp_rate = UpdateUplinkRequestLacpRate(_lacp_rate)

        update_uplink_request = cls(
            teaming_mode=teaming_mode,
            lacp_rate=lacp_rate,
        )

        update_uplink_request.additional_properties = d
        return update_uplink_request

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
