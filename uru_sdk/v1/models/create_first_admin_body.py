from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreateFirstAdminBody")


@_attrs_define
class CreateFirstAdminBody:
    """
    Attributes:
        email (str): The first admin's email address.
        password (str): The first admin's password, at least 8 characters.
        setup_code (str): The one-time setup code of the deployment, as in the code check.
        username (str): The first admin's display name, 1 to 64 characters.
    """

    email: str
    password: str
    setup_code: str
    username: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        password = self.password

        setup_code = self.setup_code

        username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "password": password,
                "setup_code": setup_code,
                "username": username,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        password = d.pop("password")

        setup_code = d.pop("setup_code")

        username = d.pop("username")

        create_first_admin_body = cls(
            email=email,
            password=password,
            setup_code=setup_code,
            username=username,
        )

        create_first_admin_body.additional_properties = d
        return create_first_admin_body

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
