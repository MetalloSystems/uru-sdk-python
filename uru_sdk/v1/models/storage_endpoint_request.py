from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.storage_endpoint_request_credential_mode import StorageEndpointRequestCredentialMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageEndpointRequest")


@_attrs_define
class StorageEndpointRequest:
    """
    Attributes:
        bucket (str): The bucket on the store, up to 255 characters.
        credential_mode (StorageEndpointRequestCredentialMode): static, assume_role or web_identity.
        name (str): The endpoint's display name, up to 64 characters.
        url (str): The store's S3 URL: http or https, a host, and no query or fragment.
        access_key_id (str | Unset): The access key id, up to 255 characters. Required in the static and assume_role
            modes, ignored in web_identity.
        ca_bundle (str | Unset): PEM certificates trusted on top of the system roots, up to 64 KiB.
        path_style (bool | Unset): True to address the bucket in the path rather than as a subdomain.
        region (str | Unset): The region requests are signed for, up to 64 characters. Empty signs as us-east-1.
        role_arn (str | Unset): The role STS issues credentials for, up to 2048 characters. Required in the assume_role
            and web_identity modes, ignored in static.
        secret_access_key (str | Unset): The secret access key, up to 1024 characters. Stored sealed and never returned,
            and needs control's encryption_key. Ignored in web_identity mode.
        sts_url (str | Unset): Where STS is asked, with the URL's rules. Empty means the endpoint's URL. Ignored in
            static mode.
    """

    bucket: str
    credential_mode: StorageEndpointRequestCredentialMode
    name: str
    url: str
    access_key_id: str | Unset = UNSET
    ca_bundle: str | Unset = UNSET
    path_style: bool | Unset = UNSET
    region: str | Unset = UNSET
    role_arn: str | Unset = UNSET
    secret_access_key: str | Unset = UNSET
    sts_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        credential_mode = self.credential_mode.value

        name = self.name

        url = self.url

        access_key_id = self.access_key_id

        ca_bundle = self.ca_bundle

        path_style = self.path_style

        region = self.region

        role_arn = self.role_arn

        secret_access_key = self.secret_access_key

        sts_url = self.sts_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bucket": bucket,
                "credential_mode": credential_mode,
                "name": name,
                "url": url,
            }
        )
        if access_key_id is not UNSET:
            field_dict["access_key_id"] = access_key_id
        if ca_bundle is not UNSET:
            field_dict["ca_bundle"] = ca_bundle
        if path_style is not UNSET:
            field_dict["path_style"] = path_style
        if region is not UNSET:
            field_dict["region"] = region
        if role_arn is not UNSET:
            field_dict["role_arn"] = role_arn
        if secret_access_key is not UNSET:
            field_dict["secret_access_key"] = secret_access_key
        if sts_url is not UNSET:
            field_dict["sts_url"] = sts_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bucket = d.pop("bucket")

        credential_mode = StorageEndpointRequestCredentialMode(d.pop("credential_mode"))

        name = d.pop("name")

        url = d.pop("url")

        access_key_id = d.pop("access_key_id", UNSET)

        ca_bundle = d.pop("ca_bundle", UNSET)

        path_style = d.pop("path_style", UNSET)

        region = d.pop("region", UNSET)

        role_arn = d.pop("role_arn", UNSET)

        secret_access_key = d.pop("secret_access_key", UNSET)

        sts_url = d.pop("sts_url", UNSET)

        storage_endpoint_request = cls(
            bucket=bucket,
            credential_mode=credential_mode,
            name=name,
            url=url,
            access_key_id=access_key_id,
            ca_bundle=ca_bundle,
            path_style=path_style,
            region=region,
            role_arn=role_arn,
            secret_access_key=secret_access_key,
            sts_url=sts_url,
        )

        storage_endpoint_request.additional_properties = d
        return storage_endpoint_request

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
