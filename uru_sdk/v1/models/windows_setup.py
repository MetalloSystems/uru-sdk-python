from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.windows_setup_phase import WindowsSetupPhase
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_setup_domain_type_0 import WindowsSetupDomainType0
    from ..models.windows_setup_interface import WindowsSetupInterface
    from ..models.windows_setup_step import WindowsSetupStep


T = TypeVar("T", bound="WindowsSetup")


@_attrs_define
class WindowsSetup:
    """
    Attributes:
        computer_name (str | Unset): The computer name the setup gives the guest.
        created_at (str | Unset): When the setup was stored.
        domain (None | Unset | WindowsSetupDomainType0): The domain the setup joins, without its password. Null for
            none.
        error (str | Unset): Why the setup failed. Empty unless phase is failed.
        id (str | Unset): Names this setup to the guest, which applies it once.
        interfaces (list[WindowsSetupInterface] | Unset): The NICs with static addresses.
        passwords_held (bool | Unset): True while the passwords are stored: until the setup ended.
        phase (WindowsSetupPhase | Unset): pending until the VM's tools run and take a setup, offered once its node
            handed it over, then as the guest reports: accepted, generalizing (sysprep runs), specializing (Windows applies
            the setup across its restarts), running_script, and done or failed.
        phase_since (str | Unset): When the setup entered its phase.
        script (str | Unset): The script the tools run after the setup. Empty when script_hidden.
        script_exit_code (int | Unset): The script's exit code, -1 when the guest restarted while it ran. 0 until it
            ran.
        script_hidden (bool | Unset): True when the caller may not change the VM's settings (vm.reconfigure): the script
            and what it wrote, which may hold passwords and keys, are then left out.
        script_output (str | Unset): The end of what the script wrote, at most 2 KiB. Empty when script_hidden.
        script_ran (bool | Unset): True once the script ran.
        steps (list[WindowsSetupStep] | Unset): What the guest found of each part of the setup once Windows applied it.
        updated_at (str | Unset): When the setup or its status last changed.
        vm_id (str | Unset): The UUID of the VM.
    """

    computer_name: str | Unset = UNSET
    created_at: str | Unset = UNSET
    domain: None | Unset | WindowsSetupDomainType0 = UNSET
    error: str | Unset = UNSET
    id: str | Unset = UNSET
    interfaces: list[WindowsSetupInterface] | Unset = UNSET
    passwords_held: bool | Unset = UNSET
    phase: WindowsSetupPhase | Unset = UNSET
    phase_since: str | Unset = UNSET
    script: str | Unset = UNSET
    script_exit_code: int | Unset = UNSET
    script_hidden: bool | Unset = UNSET
    script_output: str | Unset = UNSET
    script_ran: bool | Unset = UNSET
    steps: list[WindowsSetupStep] | Unset = UNSET
    updated_at: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_setup_domain_type_0 import WindowsSetupDomainType0

        computer_name = self.computer_name

        created_at = self.created_at

        domain: dict[str, Any] | None | Unset
        if isinstance(self.domain, Unset):
            domain = UNSET
        elif isinstance(self.domain, WindowsSetupDomainType0):
            domain = self.domain.to_dict()
        else:
            domain = self.domain

        error = self.error

        id = self.id

        interfaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interfaces, Unset):
            interfaces = []
            for interfaces_item_data in self.interfaces:
                interfaces_item = interfaces_item_data.to_dict()
                interfaces.append(interfaces_item)

        passwords_held = self.passwords_held

        phase: str | Unset = UNSET
        if not isinstance(self.phase, Unset):
            phase = self.phase.value

        phase_since = self.phase_since

        script = self.script

        script_exit_code = self.script_exit_code

        script_hidden = self.script_hidden

        script_output = self.script_output

        script_ran = self.script_ran

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        updated_at = self.updated_at

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if computer_name is not UNSET:
            field_dict["computer_name"] = computer_name
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if domain is not UNSET:
            field_dict["domain"] = domain
        if error is not UNSET:
            field_dict["error"] = error
        if id is not UNSET:
            field_dict["id"] = id
        if interfaces is not UNSET:
            field_dict["interfaces"] = interfaces
        if passwords_held is not UNSET:
            field_dict["passwords_held"] = passwords_held
        if phase is not UNSET:
            field_dict["phase"] = phase
        if phase_since is not UNSET:
            field_dict["phase_since"] = phase_since
        if script is not UNSET:
            field_dict["script"] = script
        if script_exit_code is not UNSET:
            field_dict["script_exit_code"] = script_exit_code
        if script_hidden is not UNSET:
            field_dict["script_hidden"] = script_hidden
        if script_output is not UNSET:
            field_dict["script_output"] = script_output
        if script_ran is not UNSET:
            field_dict["script_ran"] = script_ran
        if steps is not UNSET:
            field_dict["steps"] = steps
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.windows_setup_domain_type_0 import WindowsSetupDomainType0
        from ..models.windows_setup_interface import WindowsSetupInterface
        from ..models.windows_setup_step import WindowsSetupStep

        d = dict(src_dict)
        computer_name = d.pop("computer_name", UNSET)

        created_at = d.pop("created_at", UNSET)

        def _parse_domain(data: object) -> None | Unset | WindowsSetupDomainType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_windows_setup_domain_type_0 = WindowsSetupDomainType0.from_dict(data)

                return componentsschemas_windows_setup_domain_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsSetupDomainType0, data)

        domain = _parse_domain(d.pop("domain", UNSET))

        error = d.pop("error", UNSET)

        id = d.pop("id", UNSET)

        _interfaces = d.pop("interfaces", UNSET)
        interfaces: list[WindowsSetupInterface] | Unset = UNSET
        if _interfaces is not UNSET:
            interfaces = []
            for interfaces_item_data in _interfaces:
                interfaces_item = WindowsSetupInterface.from_dict(interfaces_item_data)

                interfaces.append(interfaces_item)

        passwords_held = d.pop("passwords_held", UNSET)

        _phase = d.pop("phase", UNSET)
        phase: WindowsSetupPhase | Unset
        if isinstance(_phase, Unset):
            phase = UNSET
        else:
            phase = WindowsSetupPhase(_phase)

        phase_since = d.pop("phase_since", UNSET)

        script = d.pop("script", UNSET)

        script_exit_code = d.pop("script_exit_code", UNSET)

        script_hidden = d.pop("script_hidden", UNSET)

        script_output = d.pop("script_output", UNSET)

        script_ran = d.pop("script_ran", UNSET)

        _steps = d.pop("steps", UNSET)
        steps: list[WindowsSetupStep] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = WindowsSetupStep.from_dict(steps_item_data)

                steps.append(steps_item)

        updated_at = d.pop("updated_at", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        windows_setup = cls(
            computer_name=computer_name,
            created_at=created_at,
            domain=domain,
            error=error,
            id=id,
            interfaces=interfaces,
            passwords_held=passwords_held,
            phase=phase,
            phase_since=phase_since,
            script=script,
            script_exit_code=script_exit_code,
            script_hidden=script_hidden,
            script_output=script_output,
            script_ran=script_ran,
            steps=steps,
            updated_at=updated_at,
            vm_id=vm_id,
        )

        windows_setup.additional_properties = d
        return windows_setup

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
