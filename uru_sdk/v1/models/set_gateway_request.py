from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_gateway_request import ClusterGatewayRequest


T = TypeVar("T", bound="SetGatewayRequest")


@_attrs_define
class SetGatewayRequest:
    """
    Attributes:
        network_id (str): The UUID of the external network the router reaches the outside through. It must be in every
            one of the router's clusters (422).
        cluster_gateways (list[ClusterGatewayRequest] | Unset): The address of the gateway in each other cluster of the
            router that should not get a free one picked at random.
        ip_address (str | Unset): The IPv4 address of the router's gateway in its primary cluster. Omitted means a free
            address picked at random. A taken address is refused with 409.
        snat_enabled (bool | Unset): Whether traffic from the attached networks leaves with the gateway address as its
            source. Omitted means true. A router in more than one cluster cannot have it false (422).
    """

    network_id: str
    cluster_gateways: list[ClusterGatewayRequest] | Unset = UNSET
    ip_address: str | Unset = UNSET
    snat_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_id = self.network_id

        cluster_gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cluster_gateways, Unset):
            cluster_gateways = []
            for cluster_gateways_item_data in self.cluster_gateways:
                cluster_gateways_item = cluster_gateways_item_data.to_dict()
                cluster_gateways.append(cluster_gateways_item)

        ip_address = self.ip_address

        snat_enabled = self.snat_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network_id": network_id,
            }
        )
        if cluster_gateways is not UNSET:
            field_dict["cluster_gateways"] = cluster_gateways
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if snat_enabled is not UNSET:
            field_dict["snat_enabled"] = snat_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_gateway_request import ClusterGatewayRequest

        d = dict(src_dict)
        network_id = d.pop("network_id")

        _cluster_gateways = d.pop("cluster_gateways", UNSET)
        cluster_gateways: list[ClusterGatewayRequest] | Unset = UNSET
        if _cluster_gateways is not UNSET:
            cluster_gateways = []
            for cluster_gateways_item_data in _cluster_gateways:
                cluster_gateways_item = ClusterGatewayRequest.from_dict(cluster_gateways_item_data)

                cluster_gateways.append(cluster_gateways_item)

        ip_address = d.pop("ip_address", UNSET)

        snat_enabled = d.pop("snat_enabled", UNSET)

        set_gateway_request = cls(
            network_id=network_id,
            cluster_gateways=cluster_gateways,
            ip_address=ip_address,
            snat_enabled=snat_enabled,
        )

        set_gateway_request.additional_properties = d
        return set_gateway_request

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
