from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.created_setup_token import CreatedSetupToken


T = TypeVar("T", bound="AnswerFile")


@_attrs_define
class AnswerFile:
    """
    Attributes:
        file (str | Unset): The answer file's text (JSON), ready to save as uru-install.json.
        setup_key (CreatedSetupToken | Unset): The setup key that was minted and put in the file. Absent when none was
            requested. Its secret is shown only here.
    """

    file: str | Unset = UNSET
    setup_key: CreatedSetupToken | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        setup_key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.setup_key, Unset):
            setup_key = self.setup_key.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file is not UNSET:
            field_dict["file"] = file
        if setup_key is not UNSET:
            field_dict["setup_key"] = setup_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.created_setup_token import CreatedSetupToken

        d = dict(src_dict)
        file = d.pop("file", UNSET)

        _setup_key = d.pop("setup_key", UNSET)
        setup_key: CreatedSetupToken | Unset
        if isinstance(_setup_key, Unset):
            setup_key = UNSET
        else:
            setup_key = CreatedSetupToken.from_dict(_setup_key)

        answer_file = cls(
            file=file,
            setup_key=setup_key,
        )

        answer_file.additional_properties = d
        return answer_file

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
