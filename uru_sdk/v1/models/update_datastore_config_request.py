from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.datastore_config_request import DatastoreConfigRequest


T = TypeVar("T", bound="UpdateDatastoreConfigRequest")


@_attrs_define
class UpdateDatastoreConfigRequest:
    """
    Attributes:
        cluster_ids (list[str] | Unset): Replaces the clusters the datastore is available in, one or more. An lvmthin or
            san datastore stays in its one cluster, and one in a folder in one (422). A cluster taken out must have no vm
            with a disk or an ISO on the datastore (409, naming them). The caller must manage datastores in every cluster it
            is in now and every one it adds. Omitted leaves them as they are.
        config (DatastoreConfigRequest | Unset): Holds the settings that depend on the datastore type, as when it was
            created. Only the config changes, never the type. Omitted leaves the config as it is.
    """

    cluster_ids: list[str] | Unset = UNSET
    config: DatastoreConfigRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.datastore_config_request import DatastoreConfigRequest

        d = dict(src_dict)
        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        _config = d.pop("config", UNSET)
        config: DatastoreConfigRequest | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = DatastoreConfigRequest.from_dict(_config)

        update_datastore_config_request = cls(
            cluster_ids=cluster_ids,
            config=config,
        )

        update_datastore_config_request.additional_properties = d
        return update_datastore_config_request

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
