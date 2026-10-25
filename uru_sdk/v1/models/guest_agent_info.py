from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestAgentInfo")


@_attrs_define
class GuestAgentInfo:
    """
    Attributes:
        available (bool | Unset): True when the guest agent answered.
        detail (str | Unset): Why the agent is not available. Empty when it is.
        tools_capabilities (list[str] | Unset): What the running Uru Tools take, exec (commands) and files among them.
            Empty when they do not run.
        uru_tools (bool | Unset): True when the VM's Uru Tools run. Commands and files need them.
        version (str | Unset): The guest agent's version. Empty when it did not answer.
    """

    available: bool | Unset = UNSET
    detail: str | Unset = UNSET
    tools_capabilities: list[str] | Unset = UNSET
    uru_tools: bool | Unset = UNSET
    version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        detail = self.detail

        tools_capabilities: list[str] | Unset = UNSET
        if not isinstance(self.tools_capabilities, Unset):
            tools_capabilities = self.tools_capabilities

        uru_tools = self.uru_tools

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available is not UNSET:
            field_dict["available"] = available
        if detail is not UNSET:
            field_dict["detail"] = detail
        if tools_capabilities is not UNSET:
            field_dict["tools_capabilities"] = tools_capabilities
        if uru_tools is not UNSET:
            field_dict["uru_tools"] = uru_tools
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available = d.pop("available", UNSET)

        detail = d.pop("detail", UNSET)

        tools_capabilities = cast(list[str], d.pop("tools_capabilities", UNSET))

        uru_tools = d.pop("uru_tools", UNSET)

        version = d.pop("version", UNSET)

        guest_agent_info = cls(
            available=available,
            detail=detail,
            tools_capabilities=tools_capabilities,
            uru_tools=uru_tools,
            version=version,
        )

        guest_agent_info.additional_properties = d
        return guest_agent_info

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
