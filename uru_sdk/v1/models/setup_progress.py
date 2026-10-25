from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupProgress")


@_attrs_define
class SetupProgress:
    """
    Attributes:
        checks (bool | Unset): True once an admin has moved past the deployment check step.
        cluster (bool | Unset): True once an admin has moved past the cluster step.
        completed (bool | Unset): True once the wizard was finished, which needs the four steps above.
        identity (bool | Unset): True once an admin has moved past the identity provider step.
        license_ (bool | Unset): True while a valid license is installed.
    """

    checks: bool | Unset = UNSET
    cluster: bool | Unset = UNSET
    completed: bool | Unset = UNSET
    identity: bool | Unset = UNSET
    license_: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checks = self.checks

        cluster = self.cluster

        completed = self.completed

        identity = self.identity

        license_ = self.license_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if checks is not UNSET:
            field_dict["checks"] = checks
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if completed is not UNSET:
            field_dict["completed"] = completed
        if identity is not UNSET:
            field_dict["identity"] = identity
        if license_ is not UNSET:
            field_dict["license"] = license_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        checks = d.pop("checks", UNSET)

        cluster = d.pop("cluster", UNSET)

        completed = d.pop("completed", UNSET)

        identity = d.pop("identity", UNSET)

        license_ = d.pop("license", UNSET)

        setup_progress = cls(
            checks=checks,
            cluster=cluster,
            completed=completed,
            identity=identity,
            license_=license_,
        )

        setup_progress.additional_properties = d
        return setup_progress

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
