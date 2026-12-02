from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.audit_entry_outcome import AuditEntryOutcome
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_actor import AuditActor
    from ..models.audit_resource import AuditResource


T = TypeVar("T", bound="AuditEntry")


@_attrs_define
class AuditEntry:
    """
    Attributes:
        action (str | Unset): Names what was done, as a dotted name such as vm.create, snapshot.revert or access.denied.
        actor (AuditActor | Unset): Who performed the action.
        actor_token_id (str | Unset): The id (UUID) of the API token the actor authenticated with. Absent when the actor
            did not use one.
        cluster_id (str | Unset): The UUID of the cluster the action happened in. Absent for an action on the whole
            fleet, such as a change to a person or the license, and for a refused request with no target.
        credential_id (str | Unset): The credential the action used or targeted, such as the service account secret a
            token was issued from.
        error (str | Unset): Why the action failed. Absent unless Outcome is "failed".
        id (str | Unset): The entry's own UUID.
        occurred_at (str | Unset): When the entry was recorded, as an RFC 3339 timestamp.
        outcome (AuditEntryOutcome | Unset): "requested" for the first entry of an asynchronous action, then "succeeded"
            or "failed" for its settlement. A synchronous action has one entry, "succeeded" or "failed".
        resource (AuditResource | Unset): What the action was performed on.
        task_id (str | Unset): The UUID of the task an asynchronous action started. Absent for a synchronous action.
    """

    action: str | Unset = UNSET
    actor: AuditActor | Unset = UNSET
    actor_token_id: str | Unset = UNSET
    cluster_id: str | Unset = UNSET
    credential_id: str | Unset = UNSET
    error: str | Unset = UNSET
    id: str | Unset = UNSET
    occurred_at: str | Unset = UNSET
    outcome: AuditEntryOutcome | Unset = UNSET
    resource: AuditResource | Unset = UNSET
    task_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        actor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.actor, Unset):
            actor = self.actor.to_dict()

        actor_token_id = self.actor_token_id

        cluster_id = self.cluster_id

        credential_id = self.credential_id

        error = self.error

        id = self.id

        occurred_at = self.occurred_at

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        resource: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource, Unset):
            resource = self.resource.to_dict()

        task_id = self.task_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if actor is not UNSET:
            field_dict["actor"] = actor
        if actor_token_id is not UNSET:
            field_dict["actor_token_id"] = actor_token_id
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if credential_id is not UNSET:
            field_dict["credential_id"] = credential_id
        if error is not UNSET:
            field_dict["error"] = error
        if id is not UNSET:
            field_dict["id"] = id
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if resource is not UNSET:
            field_dict["resource"] = resource
        if task_id is not UNSET:
            field_dict["task_id"] = task_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_actor import AuditActor
        from ..models.audit_resource import AuditResource

        d = dict(src_dict)
        action = d.pop("action", UNSET)

        _actor = d.pop("actor", UNSET)
        actor: AuditActor | Unset
        if isinstance(_actor, Unset):
            actor = UNSET
        else:
            actor = AuditActor.from_dict(_actor)

        actor_token_id = d.pop("actor_token_id", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        credential_id = d.pop("credential_id", UNSET)

        error = d.pop("error", UNSET)

        id = d.pop("id", UNSET)

        occurred_at = d.pop("occurred_at", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: AuditEntryOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = AuditEntryOutcome(_outcome)

        _resource = d.pop("resource", UNSET)
        resource: AuditResource | Unset
        if isinstance(_resource, Unset):
            resource = UNSET
        else:
            resource = AuditResource.from_dict(_resource)

        task_id = d.pop("task_id", UNSET)

        audit_entry = cls(
            action=action,
            actor=actor,
            actor_token_id=actor_token_id,
            cluster_id=cluster_id,
            credential_id=credential_id,
            error=error,
            id=id,
            occurred_at=occurred_at,
            outcome=outcome,
            resource=resource,
            task_id=task_id,
        )

        audit_entry.additional_properties = d
        return audit_entry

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
