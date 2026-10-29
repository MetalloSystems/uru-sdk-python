from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_uplink_request_lacp_rate import CreateUplinkRequestLacpRate
from ..models.create_uplink_request_teaming_mode import CreateUplinkRequestTeamingMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateUplinkRequest")


@_attrs_define
class CreateUplinkRequest:
    """
    Attributes:
        name (str): The uplink's display name.
        cluster_id (str | Unset): The cluster this uplink is attached to, not part of its identity. Empty means the
            deployment's only cluster, and is refused (422) once the deployment has two or more.
        lacp_rate (CreateUplinkRequestLacpRate | Unset): Slow (the default) or fast.
        teaming_mode (CreateUplinkRequestTeamingMode | Unset): Failover (the default), load_balance or lacp. The physnet
            is derived from the bridge name and is never sent.
    """

    name: str
    cluster_id: str | Unset = UNSET
    lacp_rate: CreateUplinkRequestLacpRate | Unset = UNSET
    teaming_mode: CreateUplinkRequestTeamingMode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        cluster_id = self.cluster_id

        lacp_rate: str | Unset = UNSET
        if not isinstance(self.lacp_rate, Unset):
            lacp_rate = self.lacp_rate.value

        teaming_mode: str | Unset = UNSET
        if not isinstance(self.teaming_mode, Unset):
            teaming_mode = self.teaming_mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if lacp_rate is not UNSET:
            field_dict["lacp_rate"] = lacp_rate
        if teaming_mode is not UNSET:
            field_dict["teaming_mode"] = teaming_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        cluster_id = d.pop("cluster_id", UNSET)

        _lacp_rate = d.pop("lacp_rate", UNSET)
        lacp_rate: CreateUplinkRequestLacpRate | Unset
        if isinstance(_lacp_rate, Unset):
            lacp_rate = UNSET
        else:
            lacp_rate = CreateUplinkRequestLacpRate(_lacp_rate)

        _teaming_mode = d.pop("teaming_mode", UNSET)
        teaming_mode: CreateUplinkRequestTeamingMode | Unset
        if isinstance(_teaming_mode, Unset):
            teaming_mode = UNSET
        else:
            teaming_mode = CreateUplinkRequestTeamingMode(_teaming_mode)

        create_uplink_request = cls(
            name=name,
            cluster_id=cluster_id,
            lacp_rate=lacp_rate,
            teaming_mode=teaming_mode,
        )

        create_uplink_request.additional_properties = d
        return create_uplink_request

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
