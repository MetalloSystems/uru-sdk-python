from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.guest_tools_setup_type_0_phase import GuestToolsSetupType0Phase
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_setup_step import WindowsSetupStep


T = TypeVar("T", bound="GuestToolsSetupType0")


@_attrs_define
class GuestToolsSetupType0:
    """The VM's Windows setup and how it goes. Null when it has none.

    Attributes:
        error (str | Unset): Why the setup failed.
        phase (GuestToolsSetupType0Phase | Unset): As WindowsSetup's phase.
        phase_since (str | Unset): When the setup entered its phase.
        script_exit_code (int | Unset): The script's exit code.
        script_ran (bool | Unset): True once the script ran.
        steps (list[WindowsSetupStep] | Unset): What the guest found of each part of the setup.
    """

    error: str | Unset = UNSET
    phase: GuestToolsSetupType0Phase | Unset = UNSET
    phase_since: str | Unset = UNSET
    script_exit_code: int | Unset = UNSET
    script_ran: bool | Unset = UNSET
    steps: list[WindowsSetupStep] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        phase: str | Unset = UNSET
        if not isinstance(self.phase, Unset):
            phase = self.phase.value

        phase_since = self.phase_since

        script_exit_code = self.script_exit_code

        script_ran = self.script_ran

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if phase is not UNSET:
            field_dict["phase"] = phase
        if phase_since is not UNSET:
            field_dict["phase_since"] = phase_since
        if script_exit_code is not UNSET:
            field_dict["script_exit_code"] = script_exit_code
        if script_ran is not UNSET:
            field_dict["script_ran"] = script_ran
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.windows_setup_step import WindowsSetupStep

        d = dict(src_dict)
        error = d.pop("error", UNSET)

        _phase = d.pop("phase", UNSET)
        phase: GuestToolsSetupType0Phase | Unset
        if isinstance(_phase, Unset):
            phase = UNSET
        else:
            phase = GuestToolsSetupType0Phase(_phase)

        phase_since = d.pop("phase_since", UNSET)

        script_exit_code = d.pop("script_exit_code", UNSET)

        script_ran = d.pop("script_ran", UNSET)

        _steps = d.pop("steps", UNSET)
        steps: list[WindowsSetupStep] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = WindowsSetupStep.from_dict(steps_item_data)

                steps.append(steps_item)

        guest_tools_setup_type_0 = cls(
            error=error,
            phase=phase,
            phase_since=phase_since,
            script_exit_code=script_exit_code,
            script_ran=script_ran,
            steps=steps,
        )

        guest_tools_setup_type_0.additional_properties = d
        return guest_tools_setup_type_0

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
