from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.answer_file_request_answers import AnswerFileRequestAnswers
    from ..models.create_setup_token_request import CreateSetupTokenRequest


T = TypeVar("T", bound="AnswerFileRequest")


@_attrs_define
class AnswerFileRequest:
    """
    Attributes:
        answers (AnswerFileRequestAnswers | Unset): The answer file as a JSON object, without its secrets. It is checked
            as the installer checks it.
        root_password (str | Unset): The root password in plain text, at least 8 characters. Control hashes it and puts
            only the hash in the file. Do not set it when the answers already carry root_password_hash.
        setup_key (CreateSetupTokenRequest | Unset): Mints the file's setup key, for answers.enrollment, which then
            leaves its setup_key out.
    """

    answers: AnswerFileRequestAnswers | Unset = UNSET
    root_password: str | Unset = UNSET
    setup_key: CreateSetupTokenRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        answers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.answers, Unset):
            answers = self.answers.to_dict()

        root_password = self.root_password

        setup_key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.setup_key, Unset):
            setup_key = self.setup_key.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if answers is not UNSET:
            field_dict["answers"] = answers
        if root_password is not UNSET:
            field_dict["root_password"] = root_password
        if setup_key is not UNSET:
            field_dict["setup_key"] = setup_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.answer_file_request_answers import AnswerFileRequestAnswers
        from ..models.create_setup_token_request import CreateSetupTokenRequest

        d = dict(src_dict)
        _answers = d.pop("answers", UNSET)
        answers: AnswerFileRequestAnswers | Unset
        if isinstance(_answers, Unset):
            answers = UNSET
        else:
            answers = AnswerFileRequestAnswers.from_dict(_answers)

        root_password = d.pop("root_password", UNSET)

        _setup_key = d.pop("setup_key", UNSET)
        setup_key: CreateSetupTokenRequest | Unset
        if isinstance(_setup_key, Unset):
            setup_key = UNSET
        else:
            setup_key = CreateSetupTokenRequest.from_dict(_setup_key)

        answer_file_request = cls(
            answers=answers,
            root_password=root_password,
            setup_key=setup_key,
        )

        answer_file_request.additional_properties = d
        return answer_file_request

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
