from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balancer_recommendation_status import BalancerRecommendationStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BalancerRecommendation")


@_attrs_define
class BalancerRecommendation:
    """
    Attributes:
        created_at (str | Unset): When the balancer proposed the move.
        dest_node_id (str | Unset): The UUID of the node to migrate the VM to.
        error (str | Unset): Why applying the recommendation failed. Omitted otherwise.
        id (str | Unset): The UUID of the recommendation.
        imbalance_after (float | Unset): The imbalance the balancer expects after the move.
        imbalance_before (float | Unset): The cluster's load imbalance before the move (see the balancer status's
            imbalance). Lower is more even.
        level (int | Unset): The migration threshold (1 to 5) in force when the balancer proposed the move.
        reason (str | Unset): A sentence saying why the balancer proposes the move.
        source_node_id (str | Unset): The UUID of the node the VM runs on.
        status (BalancerRecommendationStatus | Unset): Pending (proposed, not acted on), applied (the migration was
            started), dismissed (an operator rejected it), superseded (replaced by a newer pass) or failed (see error).
        task_id (str | Unset): The UUID of the migration task. Omitted until the recommendation is applied.
        vm_id (str | Unset): The UUID of the VM to migrate.
        vm_name (str | Unset): The VM's name.
    """

    created_at: str | Unset = UNSET
    dest_node_id: str | Unset = UNSET
    error: str | Unset = UNSET
    id: str | Unset = UNSET
    imbalance_after: float | Unset = UNSET
    imbalance_before: float | Unset = UNSET
    level: int | Unset = UNSET
    reason: str | Unset = UNSET
    source_node_id: str | Unset = UNSET
    status: BalancerRecommendationStatus | Unset = UNSET
    task_id: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    vm_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        dest_node_id = self.dest_node_id

        error = self.error

        id = self.id

        imbalance_after = self.imbalance_after

        imbalance_before = self.imbalance_before

        level = self.level

        reason = self.reason

        source_node_id = self.source_node_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        task_id = self.task_id

        vm_id = self.vm_id

        vm_name = self.vm_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if dest_node_id is not UNSET:
            field_dict["dest_node_id"] = dest_node_id
        if error is not UNSET:
            field_dict["error"] = error
        if id is not UNSET:
            field_dict["id"] = id
        if imbalance_after is not UNSET:
            field_dict["imbalance_after"] = imbalance_after
        if imbalance_before is not UNSET:
            field_dict["imbalance_before"] = imbalance_before
        if level is not UNSET:
            field_dict["level"] = level
        if reason is not UNSET:
            field_dict["reason"] = reason
        if source_node_id is not UNSET:
            field_dict["source_node_id"] = source_node_id
        if status is not UNSET:
            field_dict["status"] = status
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id
        if vm_name is not UNSET:
            field_dict["vm_name"] = vm_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        dest_node_id = d.pop("dest_node_id", UNSET)

        error = d.pop("error", UNSET)

        id = d.pop("id", UNSET)

        imbalance_after = d.pop("imbalance_after", UNSET)

        imbalance_before = d.pop("imbalance_before", UNSET)

        level = d.pop("level", UNSET)

        reason = d.pop("reason", UNSET)

        source_node_id = d.pop("source_node_id", UNSET)

        _status = d.pop("status", UNSET)
        status: BalancerRecommendationStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BalancerRecommendationStatus(_status)

        task_id = d.pop("task_id", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        vm_name = d.pop("vm_name", UNSET)

        balancer_recommendation = cls(
            created_at=created_at,
            dest_node_id=dest_node_id,
            error=error,
            id=id,
            imbalance_after=imbalance_after,
            imbalance_before=imbalance_before,
            level=level,
            reason=reason,
            source_node_id=source_node_id,
            status=status,
            task_id=task_id,
            vm_id=vm_id,
            vm_name=vm_name,
        )

        balancer_recommendation.additional_properties = d
        return balancer_recommendation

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
