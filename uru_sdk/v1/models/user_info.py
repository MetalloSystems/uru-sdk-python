from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_info_source import UserInfoSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.password_link_state import PasswordLinkState


T = TypeVar("T", bound="UserInfo")


@_attrs_define
class UserInfo:
    """
    Attributes:
        active (bool | Unset): False for a deactivated user, who cannot sign in.
        created_at (str | Unset): When the user was created.
        current_terms_version (str | Unset): The version of the terms of use a user must have accepted to use the API.
            Set on the caller's own profile only.
        email (str | Unset): The user's email address, unique among users (the case is ignored).
        id (str | Unset): The user's UUID.
        idp_id (str | Unset): The UUID of the identity provider the user belongs to. Absent for a local user.
        idp_name (str | Unset): That identity provider's name. Absent for a local user.
        label (str | Unset): The display name of the user's highest role, such as "Viewer", or "No access" while the
            user has no role binding.
        mfa_enrolled (bool | Unset): True when the user has a second factor. Set in the user list only.
        password_link (PasswordLinkState | Unset): The user's set-password link, absent when they have none and have set
            a password. Set in the user list only.
        provisioned (bool | Unset): True when the user's identity provider provisioned them over SCIM. Set in the user
            list only.
        source (UserInfoSource | Unset): Where the user signs in: local for a password stored here, idp for an external
            identity provider.
        terms_version (str | Unset): The version of the terms of use the user accepted, empty until they accept.
        username (str | Unset): The user's name for display.
    """

    active: bool | Unset = UNSET
    created_at: str | Unset = UNSET
    current_terms_version: str | Unset = UNSET
    email: str | Unset = UNSET
    id: str | Unset = UNSET
    idp_id: str | Unset = UNSET
    idp_name: str | Unset = UNSET
    label: str | Unset = UNSET
    mfa_enrolled: bool | Unset = UNSET
    password_link: PasswordLinkState | Unset = UNSET
    provisioned: bool | Unset = UNSET
    source: UserInfoSource | Unset = UNSET
    terms_version: str | Unset = UNSET
    username: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_at = self.created_at

        current_terms_version = self.current_terms_version

        email = self.email

        id = self.id

        idp_id = self.idp_id

        idp_name = self.idp_name

        label = self.label

        mfa_enrolled = self.mfa_enrolled

        password_link: dict[str, Any] | Unset = UNSET
        if not isinstance(self.password_link, Unset):
            password_link = self.password_link.to_dict()

        provisioned = self.provisioned

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        terms_version = self.terms_version

        username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if current_terms_version is not UNSET:
            field_dict["current_terms_version"] = current_terms_version
        if email is not UNSET:
            field_dict["email"] = email
        if id is not UNSET:
            field_dict["id"] = id
        if idp_id is not UNSET:
            field_dict["idp_id"] = idp_id
        if idp_name is not UNSET:
            field_dict["idp_name"] = idp_name
        if label is not UNSET:
            field_dict["label"] = label
        if mfa_enrolled is not UNSET:
            field_dict["mfa_enrolled"] = mfa_enrolled
        if password_link is not UNSET:
            field_dict["password_link"] = password_link
        if provisioned is not UNSET:
            field_dict["provisioned"] = provisioned
        if source is not UNSET:
            field_dict["source"] = source
        if terms_version is not UNSET:
            field_dict["terms_version"] = terms_version
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.password_link_state import PasswordLinkState

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        created_at = d.pop("created_at", UNSET)

        current_terms_version = d.pop("current_terms_version", UNSET)

        email = d.pop("email", UNSET)

        id = d.pop("id", UNSET)

        idp_id = d.pop("idp_id", UNSET)

        idp_name = d.pop("idp_name", UNSET)

        label = d.pop("label", UNSET)

        mfa_enrolled = d.pop("mfa_enrolled", UNSET)

        _password_link = d.pop("password_link", UNSET)
        password_link: PasswordLinkState | Unset
        if isinstance(_password_link, Unset):
            password_link = UNSET
        else:
            password_link = PasswordLinkState.from_dict(_password_link)

        provisioned = d.pop("provisioned", UNSET)

        _source = d.pop("source", UNSET)
        source: UserInfoSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = UserInfoSource(_source)

        terms_version = d.pop("terms_version", UNSET)

        username = d.pop("username", UNSET)

        user_info = cls(
            active=active,
            created_at=created_at,
            current_terms_version=current_terms_version,
            email=email,
            id=id,
            idp_id=idp_id,
            idp_name=idp_name,
            label=label,
            mfa_enrolled=mfa_enrolled,
            password_link=password_link,
            provisioned=provisioned,
            source=source,
            terms_version=terms_version,
            username=username,
        )

        user_info.additional_properties = d
        return user_info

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
