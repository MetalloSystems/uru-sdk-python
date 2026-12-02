from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_analytics_property import ProductAnalyticsProperty


T = TypeVar("T", bound="ProductAnalyticsEvent")


@_attrs_define
class ProductAnalyticsEvent:
    """
    Attributes:
        description (str | Unset): When control sends it, in plain words.
        envelope (list[ProductAnalyticsProperty] | Unset): What the event carries besides its properties: the id it is
            sent under, when it happened and its own id.
        name (str | Unset): The event's name.
        properties (list[ProductAnalyticsProperty] | Unset): The only properties the event may carry.
    """

    description: str | Unset = UNSET
    envelope: list[ProductAnalyticsProperty] | Unset = UNSET
    name: str | Unset = UNSET
    properties: list[ProductAnalyticsProperty] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        envelope: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.envelope, Unset):
            envelope = []
            for envelope_item_data in self.envelope:
                envelope_item = envelope_item_data.to_dict()
                envelope.append(envelope_item)

        name = self.name

        properties: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.properties, Unset):
            properties = []
            for properties_item_data in self.properties:
                properties_item = properties_item_data.to_dict()
                properties.append(properties_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if envelope is not UNSET:
            field_dict["envelope"] = envelope
        if name is not UNSET:
            field_dict["name"] = name
        if properties is not UNSET:
            field_dict["properties"] = properties

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_analytics_property import ProductAnalyticsProperty

        d = dict(src_dict)
        description = d.pop("description", UNSET)

        _envelope = d.pop("envelope", UNSET)
        envelope: list[ProductAnalyticsProperty] | Unset = UNSET
        if _envelope is not UNSET:
            envelope = []
            for envelope_item_data in _envelope:
                envelope_item = ProductAnalyticsProperty.from_dict(envelope_item_data)

                envelope.append(envelope_item)

        name = d.pop("name", UNSET)

        _properties = d.pop("properties", UNSET)
        properties: list[ProductAnalyticsProperty] | Unset = UNSET
        if _properties is not UNSET:
            properties = []
            for properties_item_data in _properties:
                properties_item = ProductAnalyticsProperty.from_dict(properties_item_data)

                properties.append(properties_item)

        product_analytics_event = cls(
            description=description,
            envelope=envelope,
            name=name,
            properties=properties,
        )

        product_analytics_event.additional_properties = d
        return product_analytics_event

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
