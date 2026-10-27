from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_support_state import NodeSupportState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.support_event import SupportEvent
    from ..models.support_grant_type_0 import SupportGrantType0
    from ..models.support_request_type_0 import SupportRequestType0


T = TypeVar("T", bound="NodeSupport")


@_attrs_define
class NodeSupport:
    """
    Attributes:
        company (str | Unset): The customer Metallo listed the node for, by the Support Access code it was turned on
            with; empty until Metallo did.
        error (str | Unset): Why the node cannot reach Metallo, or why Metallo refused it; empty when nothing is wrong.
        events (list[SupportEvent] | Unset): What happened since Support Access was turned on, newest first; empty while
            it is off, since the node's journal stays on the node.
        grant (None | SupportGrantType0 | Unset): The accepted request while state is granted; null otherwise.
        metallo_connected (bool | Unset): Whether the node is connected to Metallo now.
        pending (None | SupportRequestType0 | Unset): The request it concerns, when it concerns one.
        state (NodeSupportState | Unset): What Support Access is doing on the node: off, starting (it is being turned
            on), connecting (to Metallo), waiting (for a request), pending (a request waits for the customer's answer) or
            granted (a Metallo engineer may connect).
        window_end (None | str | Unset): When Support Access turns itself off; null while it is off.
    """

    company: str | Unset = UNSET
    error: str | Unset = UNSET
    events: list[SupportEvent] | Unset = UNSET
    grant: None | SupportGrantType0 | Unset = UNSET
    metallo_connected: bool | Unset = UNSET
    pending: None | SupportRequestType0 | Unset = UNSET
    state: NodeSupportState | Unset = UNSET
    window_end: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.support_grant_type_0 import SupportGrantType0
        from ..models.support_request_type_0 import SupportRequestType0

        company = self.company

        error = self.error

        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)

        grant: dict[str, Any] | None | Unset
        if isinstance(self.grant, Unset):
            grant = UNSET
        elif isinstance(self.grant, SupportGrantType0):
            grant = self.grant.to_dict()
        else:
            grant = self.grant

        metallo_connected = self.metallo_connected

        pending: dict[str, Any] | None | Unset
        if isinstance(self.pending, Unset):
            pending = UNSET
        elif isinstance(self.pending, SupportRequestType0):
            pending = self.pending.to_dict()
        else:
            pending = self.pending

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        window_end: None | str | Unset
        if isinstance(self.window_end, Unset):
            window_end = UNSET
        else:
            window_end = self.window_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if company is not UNSET:
            field_dict["company"] = company
        if error is not UNSET:
            field_dict["error"] = error
        if events is not UNSET:
            field_dict["events"] = events
        if grant is not UNSET:
            field_dict["grant"] = grant
        if metallo_connected is not UNSET:
            field_dict["metallo_connected"] = metallo_connected
        if pending is not UNSET:
            field_dict["pending"] = pending
        if state is not UNSET:
            field_dict["state"] = state
        if window_end is not UNSET:
            field_dict["window_end"] = window_end

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.support_event import SupportEvent
        from ..models.support_grant_type_0 import SupportGrantType0
        from ..models.support_request_type_0 import SupportRequestType0

        d = dict(src_dict)
        company = d.pop("company", UNSET)

        error = d.pop("error", UNSET)

        _events = d.pop("events", UNSET)
        events: list[SupportEvent] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = SupportEvent.from_dict(events_item_data)

                events.append(events_item)

        def _parse_grant(data: object) -> None | SupportGrantType0 | Unset:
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

        grant = _parse_grant(d.pop("grant", UNSET))

        metallo_connected = d.pop("metallo_connected", UNSET)

        def _parse_pending(data: object) -> None | SupportRequestType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_support_request_type_0 = SupportRequestType0.from_dict(data)

                return componentsschemas_support_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SupportRequestType0 | Unset, data)

        pending = _parse_pending(d.pop("pending", UNSET))

        _state = d.pop("state", UNSET)
        state: NodeSupportState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = NodeSupportState(_state)

        def _parse_window_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        window_end = _parse_window_end(d.pop("window_end", UNSET))

        node_support = cls(
            company=company,
            error=error,
            events=events,
            grant=grant,
            metallo_connected=metallo_connected,
            pending=pending,
            state=state,
            window_end=window_end,
        )

        node_support.additional_properties = d
        return node_support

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
