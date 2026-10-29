from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_endpoint_capabilities import StorageEndpointCapabilities
    from ..models.storage_endpoint_check import StorageEndpointCheck


T = TypeVar("T", bound="StorageEndpointTestResult")


@_attrs_define
class StorageEndpointTestResult:
    """
    Attributes:
        capabilities (StorageEndpointCapabilities | Unset): What the bucket offers, once the bucket check passed.
        checks (list[StorageEndpointCheck] | Unset): The checks in the order they ran: credentials, bucket, write, read,
            delete. A failed check skips every later one.
        ok (bool | Unset): True when no check failed. A warning still passes.
    """

    capabilities: StorageEndpointCapabilities | Unset = UNSET
    checks: list[StorageEndpointCheck] | Unset = UNSET
    ok: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        checks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = []
            for checks_item_data in self.checks:
                checks_item = checks_item_data.to_dict()
                checks.append(checks_item)

        ok = self.ok

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if checks is not UNSET:
            field_dict["checks"] = checks
        if ok is not UNSET:
            field_dict["ok"] = ok

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.storage_endpoint_capabilities import StorageEndpointCapabilities
        from ..models.storage_endpoint_check import StorageEndpointCheck

        d = dict(src_dict)
        _capabilities = d.pop("capabilities", UNSET)
        capabilities: StorageEndpointCapabilities | Unset
        if isinstance(_capabilities, Unset):
            capabilities = UNSET
        else:
            capabilities = StorageEndpointCapabilities.from_dict(_capabilities)

        _checks = d.pop("checks", UNSET)
        checks: list[StorageEndpointCheck] | Unset = UNSET
        if _checks is not UNSET:
            checks = []
            for checks_item_data in _checks:
                checks_item = StorageEndpointCheck.from_dict(checks_item_data)

                checks.append(checks_item)

        ok = d.pop("ok", UNSET)

        storage_endpoint_test_result = cls(
            capabilities=capabilities,
            checks=checks,
            ok=ok,
        )

        storage_endpoint_test_result.additional_properties = d
        return storage_endpoint_test_result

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
