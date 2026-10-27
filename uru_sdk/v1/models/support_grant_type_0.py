from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupportGrantType0")


@_attrs_define
class SupportGrantType0:
    """The accepted request while state is granted; null otherwise.

    Attributes:
        accepted_at (None | str | Unset): When the customer accepted, as an RFC 3339 timestamp.
        code (str | Unset): The short code the console and the Customer Portal show for the request.
        connections (int | Unset): How many engineer connections are open now.
        engineer_email (str | Unset): The engineer's Metallo email address.
        engineer_name (str | Unset): The Metallo support engineer the request is for.
        granted_until (None | str | Unset): When the grant ends, as an RFC 3339 timestamp.
        reason (str | Unset): Why the engineer asked, in their words.
        request_id (str | Unset): The request's id, as the Customer Portal names it.
        ticket_key (str | Unset): The support ticket the request is for, e.g. "SUP-1234".
        ticket_requester (str | Unset): Who opened the ticket.
    """

    accepted_at: None | str | Unset = UNSET
    code: str | Unset = UNSET
    connections: int | Unset = UNSET
    engineer_email: str | Unset = UNSET
    engineer_name: str | Unset = UNSET
    granted_until: None | str | Unset = UNSET
    reason: str | Unset = UNSET
    request_id: str | Unset = UNSET
    ticket_key: str | Unset = UNSET
    ticket_requester: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        else:
            accepted_at = self.accepted_at

        code = self.code

        connections = self.connections

        engineer_email = self.engineer_email

        engineer_name = self.engineer_name

        granted_until: None | str | Unset
        if isinstance(self.granted_until, Unset):
            granted_until = UNSET
        else:
            granted_until = self.granted_until

        reason = self.reason

        request_id = self.request_id

        ticket_key = self.ticket_key

        ticket_requester = self.ticket_requester

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if code is not UNSET:
            field_dict["code"] = code
        if connections is not UNSET:
            field_dict["connections"] = connections
        if engineer_email is not UNSET:
            field_dict["engineer_email"] = engineer_email
        if engineer_name is not UNSET:
            field_dict["engineer_name"] = engineer_name
        if granted_until is not UNSET:
            field_dict["granted_until"] = granted_until
        if reason is not UNSET:
            field_dict["reason"] = reason
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if ticket_key is not UNSET:
            field_dict["ticket_key"] = ticket_key
        if ticket_requester is not UNSET:
            field_dict["ticket_requester"] = ticket_requester

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_accepted_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at", UNSET))

        code = d.pop("code", UNSET)

        connections = d.pop("connections", UNSET)

        engineer_email = d.pop("engineer_email", UNSET)

        engineer_name = d.pop("engineer_name", UNSET)

        def _parse_granted_until(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        granted_until = _parse_granted_until(d.pop("granted_until", UNSET))

        reason = d.pop("reason", UNSET)

        request_id = d.pop("request_id", UNSET)

        ticket_key = d.pop("ticket_key", UNSET)

        ticket_requester = d.pop("ticket_requester", UNSET)

        support_grant_type_0 = cls(
            accepted_at=accepted_at,
            code=code,
            connections=connections,
            engineer_email=engineer_email,
            engineer_name=engineer_name,
            granted_until=granted_until,
            reason=reason,
            request_id=request_id,
            ticket_key=ticket_key,
            ticket_requester=ticket_requester,
        )

        support_grant_type_0.additional_properties = d
        return support_grant_type_0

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
