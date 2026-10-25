from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.updates_check import UpdatesCheck


T = TypeVar("T", bound="DeploymentChecks")


@_attrs_define
class DeploymentChecks:
    """
    Attributes:
        auth_base_url (str | Unset): Http.auth.base_url: the origin the UI has to be served from for sign-in redirects
            to come back to it.
        encryption_key (bool | Unset): Whether encryption_key is set: without it identity providers, Ceph datastores and
            iSCSI targets with CHAP cannot be created, since each stores a secret encrypted with it.
        metrics (bool | Unset): Whether VM, node and datastore metrics history is recorded.
        node_auth (bool | Unset): True when the message bus admits a node only by that certificate.
        node_bus_url (str | Unset): The message bus address a node is handed when it redeems a setup key, and must be
            reachable from the nodes.
        node_network_endpoint (str | Unset): The SDN controller address a node is handed with it, and must be reachable
            from the nodes too.
        overlay_encapsulation (str | Unset): The overlay tunnel type nodes are told to use. Empty leaves it to the node.
        pki (bool | Unset): True when nodes are issued certificates when they enroll.
        updates (UpdatesCheck | Unset): The update server setting: whether control looks for new node image releases,
            and where.
    """

    auth_base_url: str | Unset = UNSET
    encryption_key: bool | Unset = UNSET
    metrics: bool | Unset = UNSET
    node_auth: bool | Unset = UNSET
    node_bus_url: str | Unset = UNSET
    node_network_endpoint: str | Unset = UNSET
    overlay_encapsulation: str | Unset = UNSET
    pki: bool | Unset = UNSET
    updates: UpdatesCheck | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auth_base_url = self.auth_base_url

        encryption_key = self.encryption_key

        metrics = self.metrics

        node_auth = self.node_auth

        node_bus_url = self.node_bus_url

        node_network_endpoint = self.node_network_endpoint

        overlay_encapsulation = self.overlay_encapsulation

        pki = self.pki

        updates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.updates, Unset):
            updates = self.updates.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auth_base_url is not UNSET:
            field_dict["auth_base_url"] = auth_base_url
        if encryption_key is not UNSET:
            field_dict["encryption_key"] = encryption_key
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if node_auth is not UNSET:
            field_dict["node_auth"] = node_auth
        if node_bus_url is not UNSET:
            field_dict["node_bus_url"] = node_bus_url
        if node_network_endpoint is not UNSET:
            field_dict["node_network_endpoint"] = node_network_endpoint
        if overlay_encapsulation is not UNSET:
            field_dict["overlay_encapsulation"] = overlay_encapsulation
        if pki is not UNSET:
            field_dict["pki"] = pki
        if updates is not UNSET:
            field_dict["updates"] = updates

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.updates_check import UpdatesCheck

        d = dict(src_dict)
        auth_base_url = d.pop("auth_base_url", UNSET)

        encryption_key = d.pop("encryption_key", UNSET)

        metrics = d.pop("metrics", UNSET)

        node_auth = d.pop("node_auth", UNSET)

        node_bus_url = d.pop("node_bus_url", UNSET)

        node_network_endpoint = d.pop("node_network_endpoint", UNSET)

        overlay_encapsulation = d.pop("overlay_encapsulation", UNSET)

        pki = d.pop("pki", UNSET)

        _updates = d.pop("updates", UNSET)
        updates: UpdatesCheck | Unset
        if isinstance(_updates, Unset):
            updates = UNSET
        else:
            updates = UpdatesCheck.from_dict(_updates)

        deployment_checks = cls(
            auth_base_url=auth_base_url,
            encryption_key=encryption_key,
            metrics=metrics,
            node_auth=node_auth,
            node_bus_url=node_bus_url,
            node_network_endpoint=node_network_endpoint,
            overlay_encapsulation=overlay_encapsulation,
            pki=pki,
            updates=updates,
        )

        deployment_checks.additional_properties = d
        return deployment_checks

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
