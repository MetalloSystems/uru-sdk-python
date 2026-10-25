from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_support_summary_state import NodeSupportSummaryState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.support_grant_type_0 import SupportGrantType0


T = TypeVar("T", bound="NodeSupportSummary")


@_attrs_define
class NodeSupportSummary:
    """What Metallo Support Access is doing on the node. Omitted while it is off, and where nothing derived it.

    Attributes:
        current (bool | Unset): False while the node is offline, so the state is its last word and a session may be
            going on unseen.
        grant (None | SupportGrantType0 | Unset): The request it concerns, when it concerns one.
        state (NodeSupportSummaryState | Unset): What Support Access is doing on the node: starting (the console is
            opening it), connecting (to Metallo), waiting (for a request), pending (a request waits for the customer at the
            console) or granted (a Metallo engineer may connect).
        window_end (None | str | Unset): When Support Access turns itself off.
    """

    current: bool | Unset = UNSET
    grant: None | SupportGrantType0 | Unset = UNSET
    state: NodeSupportSummaryState | Unset = UNSET
    window_end: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.support_grant_type_0 import SupportGrantType0

        current = self.current

        grant: dict[str, Any] | None | Unset
        if isinstance(self.grant, Unset):
            grant = UNSET
        elif isinstance(self.grant, SupportGrantType0):
            grant = self.grant.to_dict()
        else:
            grant = self.grant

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
        if current is not UNSET:
            field_dict["current"] = current
        if grant is not UNSET:
            field_dict["grant"] = grant
        if state is not UNSET:
            field_dict["state"] = state
        if window_end is not UNSET:
            field_dict["window_end"] = window_end

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.support_grant_type_0 import SupportGrantType0

        d = dict(src_dict)
        current = d.pop("current", UNSET)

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

        _state = d.pop("state", UNSET)
        state: NodeSupportSummaryState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = NodeSupportSummaryState(_state)

        def _parse_window_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        window_end = _parse_window_end(d.pop("window_end", UNSET))

        node_support_summary = cls(
            current=current,
            grant=grant,
            state=state,
            window_end=window_end,
        )

        node_support_summary.additional_properties = d
        return node_support_summary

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
