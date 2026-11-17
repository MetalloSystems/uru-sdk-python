from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.storage_endpoint_credential_mode import StorageEndpointCredentialMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_endpoint_web_identity import StorageEndpointWebIdentity


T = TypeVar("T", bound="StorageEndpoint")


@_attrs_define
class StorageEndpoint:
    """
    Attributes:
        access_key_id (str | Unset): The access key id, empty in web_identity mode.
        backups (int | Unset): How many backups are on the endpoint. While any are, the endpoint cannot be deleted, and
            changing its URL or bucket leaves them where restore and delete no longer look.
        bucket (str | Unset): The bucket on the store.
        ca_bundle (str | Unset): PEM certificates trusted on top of the system roots, for a store whose certificate a
            private CA signed. Empty when none.
        created_at (str | Unset): When the endpoint was created.
        credential_mode (StorageEndpointCredentialMode | Unset): How Uru gets credentials: static (an access key),
            assume_role (an access key exchanged with STS for a role's temporary credentials) or web_identity (a token Uru
            signs, exchanged with STS for a role's temporary credentials, with no key stored).
        has_secret (bool | Unset): True when a secret access key is stored.
        id (str | Unset): The endpoint's id (UUID).
        name (str | Unset): The endpoint's display name.
        path_style (bool | Unset): True to address the bucket in the path (https://host/bucket) rather than as a
            subdomain (https://bucket.host). Most self-hosted stores need it.
        region (str | Unset): The region requests are signed for. Empty signs as us-east-1, which most self-hosted
            stores accept.
        role_arn (str | Unset): The role STS issues credentials for, in the assume_role and web_identity modes.
        sts_url (str | Unset): Where STS is asked. Empty means the endpoint's URL, which MinIO and Ceph serve STS on.
            AWS needs https://sts.<region>.amazonaws.com.
        updated_at (str | Unset): When the endpoint was last changed.
        url (str | Unset): The store's S3 URL, e.g. "https://s3.eu-west-3.amazonaws.com" or
            "https://minio.example.com:9000".
        web_identity (StorageEndpointWebIdentity | Unset): What the store's trust policy for the role must accept, in
            web_identity mode only.
    """

    access_key_id: str | Unset = UNSET
    backups: int | Unset = UNSET
    bucket: str | Unset = UNSET
    ca_bundle: str | Unset = UNSET
    created_at: str | Unset = UNSET
    credential_mode: StorageEndpointCredentialMode | Unset = UNSET
    has_secret: bool | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    path_style: bool | Unset = UNSET
    region: str | Unset = UNSET
    role_arn: str | Unset = UNSET
    sts_url: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    url: str | Unset = UNSET
    web_identity: StorageEndpointWebIdentity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access_key_id = self.access_key_id

        backups = self.backups

        bucket = self.bucket

        ca_bundle = self.ca_bundle

        created_at = self.created_at

        credential_mode: str | Unset = UNSET
        if not isinstance(self.credential_mode, Unset):
            credential_mode = self.credential_mode.value

        has_secret = self.has_secret

        id = self.id

        name = self.name

        path_style = self.path_style

        region = self.region

        role_arn = self.role_arn

        sts_url = self.sts_url

        updated_at = self.updated_at

        url = self.url

        web_identity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.web_identity, Unset):
            web_identity = self.web_identity.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if access_key_id is not UNSET:
            field_dict["access_key_id"] = access_key_id
        if backups is not UNSET:
            field_dict["backups"] = backups
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if ca_bundle is not UNSET:
            field_dict["ca_bundle"] = ca_bundle
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if credential_mode is not UNSET:
            field_dict["credential_mode"] = credential_mode
        if has_secret is not UNSET:
            field_dict["has_secret"] = has_secret
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if path_style is not UNSET:
            field_dict["path_style"] = path_style
        if region is not UNSET:
            field_dict["region"] = region
        if role_arn is not UNSET:
            field_dict["role_arn"] = role_arn
        if sts_url is not UNSET:
            field_dict["sts_url"] = sts_url
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if url is not UNSET:
            field_dict["url"] = url
        if web_identity is not UNSET:
            field_dict["web_identity"] = web_identity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.storage_endpoint_web_identity import StorageEndpointWebIdentity

        d = dict(src_dict)
        access_key_id = d.pop("access_key_id", UNSET)

        backups = d.pop("backups", UNSET)

        bucket = d.pop("bucket", UNSET)

        ca_bundle = d.pop("ca_bundle", UNSET)

        created_at = d.pop("created_at", UNSET)

        _credential_mode = d.pop("credential_mode", UNSET)
        credential_mode: StorageEndpointCredentialMode | Unset
        if isinstance(_credential_mode, Unset):
            credential_mode = UNSET
        else:
            credential_mode = StorageEndpointCredentialMode(_credential_mode)

        has_secret = d.pop("has_secret", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        path_style = d.pop("path_style", UNSET)

        region = d.pop("region", UNSET)

        role_arn = d.pop("role_arn", UNSET)

        sts_url = d.pop("sts_url", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        url = d.pop("url", UNSET)

        _web_identity = d.pop("web_identity", UNSET)
        web_identity: StorageEndpointWebIdentity | Unset
        if isinstance(_web_identity, Unset):
            web_identity = UNSET
        else:
            web_identity = StorageEndpointWebIdentity.from_dict(_web_identity)

        storage_endpoint = cls(
            access_key_id=access_key_id,
            backups=backups,
            bucket=bucket,
            ca_bundle=ca_bundle,
            created_at=created_at,
            credential_mode=credential_mode,
            has_secret=has_secret,
            id=id,
            name=name,
            path_style=path_style,
            region=region,
            role_arn=role_arn,
            sts_url=sts_url,
            updated_at=updated_at,
            url=url,
            web_identity=web_identity,
        )

        storage_endpoint.additional_properties = d
        return storage_endpoint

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
