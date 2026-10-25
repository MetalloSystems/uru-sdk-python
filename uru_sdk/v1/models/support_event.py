from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.support_event_type import SupportEventType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.support_grant_type_0 import SupportGrantType0


T = TypeVar("T", bound="SupportEvent")


@_attrs_define
class SupportEvent:
    """
    Attributes:
        actor (str | Unset): Who acted on the node: the console's process, or the engineer.
        at (None | str | Unset): When it happened, by the node's clock.
        bytes_in (int | Unset): The bytes the engineer sent the node over the connection.
        bytes_out (int | Unset): The bytes the node sent the engineer over the connection.
        connection (int | Unset): The engineer connection a session event is about: 1 for a grant's first, 2 for its
            second.
        count (int | Unset): How many events a gap lost, or deliveries were refused.
        reason (str | Unset): Why a window, grant or connection ended.
        received_at (str | Unset): When control received it.
        request (None | SupportGrantType0 | Unset): The request it concerns, when it concerns one.
        seq (int | Unset): The event's place in the node's journal.
        type_ (SupportEventType | Unset): What happened: enabled, disabled, request_received, request_accepted,
            request_declined, request_expired, request_revoked, grant_ended, session_started, session_ended, gap (events
            were lost on the node) or invalid_deliveries (requests the node refused).
    """

    actor: str | Unset = UNSET
    at: None | str | Unset = UNSET
    bytes_in: int | Unset = UNSET
    bytes_out: int | Unset = UNSET
    connection: int | Unset = UNSET
    count: int | Unset = UNSET
    reason: str | Unset = UNSET
    received_at: str | Unset = UNSET
    request: None | SupportGrantType0 | Unset = UNSET
    seq: int | Unset = UNSET
    type_: SupportEventType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.support_grant_type_0 import SupportGrantType0

        actor = self.actor

        at: None | str | Unset
        if isinstance(self.at, Unset):
            at = UNSET
        else:
            at = self.at

        bytes_in = self.bytes_in

        bytes_out = self.bytes_out

        connection = self.connection

        count = self.count

        reason = self.reason

        received_at = self.received_at

        request: dict[str, Any] | None | Unset
        if isinstance(self.request, Unset):
            request = UNSET
        elif isinstance(self.request, SupportGrantType0):
            request = self.request.to_dict()
        else:
            request = self.request

        seq = self.seq

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if actor is not UNSET:
            field_dict["actor"] = actor
        if at is not UNSET:
            field_dict["at"] = at
        if bytes_in is not UNSET:
            field_dict["bytes_in"] = bytes_in
        if bytes_out is not UNSET:
            field_dict["bytes_out"] = bytes_out
        if connection is not UNSET:
            field_dict["connection"] = connection
        if count is not UNSET:
            field_dict["count"] = count
        if reason is not UNSET:
            field_dict["reason"] = reason
        if received_at is not UNSET:
            field_dict["received_at"] = received_at
        if request is not UNSET:
            field_dict["request"] = request
        if seq is not UNSET:
            field_dict["seq"] = seq
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.support_grant_type_0 import SupportGrantType0

        d = dict(src_dict)
        actor = d.pop("actor", UNSET)

        def _parse_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        at = _parse_at(d.pop("at", UNSET))

        bytes_in = d.pop("bytes_in", UNSET)

        bytes_out = d.pop("bytes_out", UNSET)

        connection = d.pop("connection", UNSET)

        count = d.pop("count", UNSET)

        reason = d.pop("reason", UNSET)

        received_at = d.pop("received_at", UNSET)

        def _parse_request(data: object) -> None | SupportGrantType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_support_grant_type_0 = SupportGrantType0.from_dict(data)

                return componentsschemas_support_grant_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SupportGrantType0 | Unset, data)

        request = _parse_request(d.pop("request", UNSET))

        seq = d.pop("seq", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: SupportEventType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = SupportEventType(_type_)

        support_event = cls(
            actor=actor,
            at=at,
            bytes_in=bytes_in,
            bytes_out=bytes_out,
            connection=connection,
            count=count,
            reason=reason,
            received_at=received_at,
            request=request,
            seq=seq,
            type_=type_,
        )

        support_event.additional_properties = d
        return support_event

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
