from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.access_change import AccessChange
    from ..models.access_kept import AccessKept
    from ..models.access_refusal import AccessRefusal
    from ..models.folder_delete_preview_moves import FolderDeletePreviewMoves


T = TypeVar("T", bound="FolderDeletePreview")


@_attrs_define
class FolderDeletePreview:
    """
    Attributes:
        changes (list[AccessChange] | Unset): Whose access changes: one row per user, service account or group and per
            way it changes. Empty when details_hidden.
        details_hidden (bool | Unset): True when the caller may not read the permissions on what moves or where it
            lands: only the verdict and resource_count are given.
        kept (list[AccessKept] | Unset): Who holds a permission on a moved resource itself, which moves with it, so that
            access stays. Empty when details_hidden.
        moves (FolderDeletePreviewMoves | Unset): What moves of what the caller is shown, by kind: vm, datastore,
            network, router, security_group, disk_image or iso, every kind of the folder's type present.
        moves_unshown (bool | Unset): True when the delete also moves something the caller is not shown (an item it
            cannot read, or a system VM). How many is not given.
        other_resources (bool | Unset): True when the move changes someone's access to resources the caller may not read
            too. They are never counted or named.
        principal_count (int | Unset): How many users and service accounts the move changes access for. Left out when it
            is none, and when details_hidden.
        refusal (AccessRefusal | Unset): Set when the move would be refused: the first access it moves beyond what the
            caller holds.
        resource_count (int | Unset): How many resources the caller reads the move changes someone's access to.
    """

    changes: list[AccessChange] | Unset = UNSET
    details_hidden: bool | Unset = UNSET
    kept: list[AccessKept] | Unset = UNSET
    moves: FolderDeletePreviewMoves | Unset = UNSET
    moves_unshown: bool | Unset = UNSET
    other_resources: bool | Unset = UNSET
    principal_count: int | Unset = UNSET
    refusal: AccessRefusal | Unset = UNSET
    resource_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = []
            for changes_item_data in self.changes:
                changes_item = changes_item_data.to_dict()
                changes.append(changes_item)

        details_hidden = self.details_hidden

        kept: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.kept, Unset):
            kept = []
            for kept_item_data in self.kept:
                kept_item = kept_item_data.to_dict()
                kept.append(kept_item)

        moves: dict[str, Any] | Unset = UNSET
        if not isinstance(self.moves, Unset):
            moves = self.moves.to_dict()

        moves_unshown = self.moves_unshown

        other_resources = self.other_resources

        principal_count = self.principal_count

        refusal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.refusal, Unset):
            refusal = self.refusal.to_dict()

        resource_count = self.resource_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if changes is not UNSET:
            field_dict["changes"] = changes
        if details_hidden is not UNSET:
            field_dict["details_hidden"] = details_hidden
        if kept is not UNSET:
            field_dict["kept"] = kept
        if moves is not UNSET:
            field_dict["moves"] = moves
        if moves_unshown is not UNSET:
            field_dict["moves_unshown"] = moves_unshown
        if other_resources is not UNSET:
            field_dict["other_resources"] = other_resources
        if principal_count is not UNSET:
            field_dict["principal_count"] = principal_count
        if refusal is not UNSET:
            field_dict["refusal"] = refusal
        if resource_count is not UNSET:
            field_dict["resource_count"] = resource_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.access_change import AccessChange
        from ..models.access_kept import AccessKept
        from ..models.access_refusal import AccessRefusal
        from ..models.folder_delete_preview_moves import FolderDeletePreviewMoves

        d = dict(src_dict)
        _changes = d.pop("changes", UNSET)
        changes: list[AccessChange] | Unset = UNSET
        if _changes is not UNSET:
            changes = []
            for changes_item_data in _changes:
                changes_item = AccessChange.from_dict(changes_item_data)

                changes.append(changes_item)

        details_hidden = d.pop("details_hidden", UNSET)

        _kept = d.pop("kept", UNSET)
        kept: list[AccessKept] | Unset = UNSET
        if _kept is not UNSET:
            kept = []
            for kept_item_data in _kept:
                kept_item = AccessKept.from_dict(kept_item_data)

                kept.append(kept_item)

        _moves = d.pop("moves", UNSET)
        moves: FolderDeletePreviewMoves | Unset
        if isinstance(_moves, Unset):
            moves = UNSET
        else:
            moves = FolderDeletePreviewMoves.from_dict(_moves)

        moves_unshown = d.pop("moves_unshown", UNSET)

        other_resources = d.pop("other_resources", UNSET)

        principal_count = d.pop("principal_count", UNSET)

        _refusal = d.pop("refusal", UNSET)
        refusal: AccessRefusal | Unset
        if isinstance(_refusal, Unset):
            refusal = UNSET
        else:
            refusal = AccessRefusal.from_dict(_refusal)

        resource_count = d.pop("resource_count", UNSET)

        folder_delete_preview = cls(
            changes=changes,
            details_hidden=details_hidden,
            kept=kept,
            moves=moves,
            moves_unshown=moves_unshown,
            other_resources=other_resources,
            principal_count=principal_count,
            refusal=refusal,
            resource_count=resource_count,
        )

        folder_delete_preview.additional_properties = d
        return folder_delete_preview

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
