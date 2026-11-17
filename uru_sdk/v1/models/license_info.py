from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.license_info_status import LicenseInfoStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.license_info_limits import LicenseInfoLimits
    from ..models.license_info_usage import LicenseInfoUsage


T = TypeVar("T", bound="LicenseInfo")


@_attrs_define
class LicenseInfo:
    """
    Attributes:
        company (str | Unset): The name of the company the license was issued to.
        edition (str | Unset): The license's edition name.
        eval_ (bool | Unset): Marks an evaluation license.
        expires_at (str | Unset): Omitted for a license that never expires.
        features (list[str] | Unset): The extra feature flags this license enables.
        installation_id (str | Unset): This deployment's id, the installation a license key is allocated to in the
            Metallo Customer Portal. A key allocated to another installation does not install. Present with or without a key
            installed.
        license_id (str | Unset): The license's own ID. Absent when no license is installed.
        limits (LicenseInfoLimits | Unset): Maps a capacity metric (e.g. "sockets", "vms") to its licensed maximum.
            Enforced: sockets at node enrollment, vms at VM creation.
        revoked_at (str | Unset): Set only when the Metallo Systems license service has confirmed this key was revoked;
            omitted otherwise.
        status (LicenseInfoStatus | Unset): Valid for a license in force, expired when its end date has passed, revoked
            when Metallo Systems revoked the key, missing when none is installed or the stored one no longer verifies,
            tampered when the running software failed its integrity check.
        updated_at (str | Unset): When the key was last installed or replaced.
        usage (LicenseInfoUsage | Unset): The deployment's current consumption per metered metric, filled on GET
            /license for a caller with license.manage; a metric the platform cannot meter is absent.
    """

    company: str | Unset = UNSET
    edition: str | Unset = UNSET
    eval_: bool | Unset = UNSET
    expires_at: str | Unset = UNSET
    features: list[str] | Unset = UNSET
    installation_id: str | Unset = UNSET
    license_id: str | Unset = UNSET
    limits: LicenseInfoLimits | Unset = UNSET
    revoked_at: str | Unset = UNSET
    status: LicenseInfoStatus | Unset = UNSET
    updated_at: str | Unset = UNSET
    usage: LicenseInfoUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company = self.company

        edition = self.edition

        eval_ = self.eval_

        expires_at = self.expires_at

        features: list[str] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        installation_id = self.installation_id

        license_id = self.license_id

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        revoked_at = self.revoked_at

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        updated_at = self.updated_at

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if company is not UNSET:
            field_dict["company"] = company
        if edition is not UNSET:
            field_dict["edition"] = edition
        if eval_ is not UNSET:
            field_dict["eval"] = eval_
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if features is not UNSET:
            field_dict["features"] = features
        if installation_id is not UNSET:
            field_dict["installation_id"] = installation_id
        if license_id is not UNSET:
            field_dict["license_id"] = license_id
        if limits is not UNSET:
            field_dict["limits"] = limits
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.license_info_limits import LicenseInfoLimits
        from ..models.license_info_usage import LicenseInfoUsage

        d = dict(src_dict)
        company = d.pop("company", UNSET)

        edition = d.pop("edition", UNSET)

        eval_ = d.pop("eval", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        features = cast(list[str], d.pop("features", UNSET))

        installation_id = d.pop("installation_id", UNSET)

        license_id = d.pop("license_id", UNSET)

        _limits = d.pop("limits", UNSET)
        limits: LicenseInfoLimits | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = LicenseInfoLimits.from_dict(_limits)

        revoked_at = d.pop("revoked_at", UNSET)

        _status = d.pop("status", UNSET)
        status: LicenseInfoStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = LicenseInfoStatus(_status)

        updated_at = d.pop("updated_at", UNSET)

        _usage = d.pop("usage", UNSET)
        usage: LicenseInfoUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = LicenseInfoUsage.from_dict(_usage)

        license_info = cls(
            company=company,
            edition=edition,
            eval_=eval_,
            expires_at=expires_at,
            features=features,
            installation_id=installation_id,
            license_id=license_id,
            limits=limits,
            revoked_at=revoked_at,
            status=status,
            updated_at=updated_at,
            usage=usage,
        )

        license_info.additional_properties = d
        return license_info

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
