from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.guest_tools_status import GuestToolsStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.guest_file_system import GuestFileSystem
    from ..models.guest_memory_type_0 import GuestMemoryType0
    from ..models.guest_tools_interface import GuestToolsInterface
    from ..models.guest_tools_os_type_0 import GuestToolsOSType0
    from ..models.guest_tools_setup_type_0 import GuestToolsSetupType0
    from ..models.guest_tools_update_type_0 import GuestToolsUpdateType0


T = TypeVar("T", bound="GuestTools")


@_attrs_define
class GuestTools:
    """
    Attributes:
        booted_at (None | str | Unset): When the guest booted, by its own clock. Null when unknown.
        build (int | Unset): The tools' release build (UTC YYYYMMDDHHMMSS), as they last reported it. 0 when they never
            did, or for a build that was not stamped.
        capabilities (list[str] | Unset): What the tools can do beyond reporting, as their hello named it: update (take
            their node's build) and windows-setup (set a Windows guest up at its first boot). Empty until they answered.
        domain (str | Unset): The DNS domain the guest names itself in, or its Windows domain. Empty when it has none.
        file_systems (list[GuestFileSystem] | Unset): The file systems on the guest's own disks, the root (or the system
            drive) first, as the tools last reported them.
        ha_held_since (None | str | Unset): When guest monitoring stopped resetting the VM, having reset it as often as
            its cluster allows in an hour. It leaves the VM alone until it next stops. Null when it does not.
        ha_resets (list[str] | Unset): When HA's guest monitoring reset the VM because its Uru Tools had stopped
            answering: its last reset, and those of the hour before it, oldest first. Empty once the VM stops.
        hostname (str | Unset): The guest's own hostname, which can differ from the VM's name.
        interfaces (list[GuestToolsInterface] | Unset): The guest's network interfaces with the addresses it has on
            them, which can differ from the ones Uru assigned.
        memory (GuestMemoryType0 | None | Unset): The guest's memory, as the tools last reported it. Null when they
            never did.
        node_build (int | Unset): The Uru Tools build the VM's node carries, 0 for none.
        os (GuestToolsOSType0 | None | Unset): The guest's operating system, as the tools last reported it. Null when
            they never did.
        outdated (bool | Unset): The VM's node carries a newer build on its Uru Tools disc, which the tools can be
            updated from.
        reported_at (None | str | Unset): When what the tools report last changed. Null when they never reported.
        status (GuestToolsStatus | Unset): not_installed: no Uru Tools ever answered in this VM. not_running: they did,
            but do not now (the VM is stopped or paused, or the tools were stopped). running: they answer. not_responding:
            they answered, still hold their port, but stopped sending heartbeats (a hung guest or daemon). restart_required:
            the VM runs without the Uru Tools channel, which its node adds to a running VM, and could not add to this one
            (no free port), so it gets it when next powered on from Uru (a restart inside the guest is not enough). unknown:
            the VM's node is offline, or another node is taking it over.
        status_since (None | str | Unset): When the tools entered the state their node last reported. Null when none was
            reported.
        updatable (bool | Unset): The tools can be updated to their node's build now (POST /vms/{id}/tools/update): they
            run, are outdated, can update themselves, no update is under way, and the cluster's tools_update is not off.
        update (GuestToolsUpdateType0 | None | Unset): The node's update of the tools to its build in this run of the
            VM. Null when none ran, or once the tools run the new build.
        usage_reported_at (None | str | Unset): When the memory and file systems last changed. Null when the tools never
            reported them.
        version (str | Unset): The tools' version, as they last reported it. Empty when they never did.
        windows_setup (GuestToolsSetupType0 | None | Unset): The VM's Windows setup and how it goes. Null when it has
            none.
    """

    booted_at: None | str | Unset = UNSET
    build: int | Unset = UNSET
    capabilities: list[str] | Unset = UNSET
    domain: str | Unset = UNSET
    file_systems: list[GuestFileSystem] | Unset = UNSET
    ha_held_since: None | str | Unset = UNSET
    ha_resets: list[str] | Unset = UNSET
    hostname: str | Unset = UNSET
    interfaces: list[GuestToolsInterface] | Unset = UNSET
    memory: GuestMemoryType0 | None | Unset = UNSET
    node_build: int | Unset = UNSET
    os: GuestToolsOSType0 | None | Unset = UNSET
    outdated: bool | Unset = UNSET
    reported_at: None | str | Unset = UNSET
    status: GuestToolsStatus | Unset = UNSET
    status_since: None | str | Unset = UNSET
    updatable: bool | Unset = UNSET
    update: GuestToolsUpdateType0 | None | Unset = UNSET
    usage_reported_at: None | str | Unset = UNSET
    version: str | Unset = UNSET
    windows_setup: GuestToolsSetupType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.guest_memory_type_0 import GuestMemoryType0
        from ..models.guest_tools_os_type_0 import GuestToolsOSType0
        from ..models.guest_tools_setup_type_0 import GuestToolsSetupType0
        from ..models.guest_tools_update_type_0 import GuestToolsUpdateType0

        booted_at: None | str | Unset
        if isinstance(self.booted_at, Unset):
            booted_at = UNSET
        else:
            booted_at = self.booted_at

        build = self.build

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        domain = self.domain

        file_systems: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.file_systems, Unset):
            file_systems = []
            for file_systems_item_data in self.file_systems:
                file_systems_item = file_systems_item_data.to_dict()
                file_systems.append(file_systems_item)

        ha_held_since: None | str | Unset
        if isinstance(self.ha_held_since, Unset):
            ha_held_since = UNSET
        else:
            ha_held_since = self.ha_held_since

        ha_resets: list[str] | Unset = UNSET
        if not isinstance(self.ha_resets, Unset):
            ha_resets = self.ha_resets

        hostname = self.hostname

        interfaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interfaces, Unset):
            interfaces = []
            for interfaces_item_data in self.interfaces:
                interfaces_item = interfaces_item_data.to_dict()
                interfaces.append(interfaces_item)

        memory: dict[str, Any] | None | Unset
        if isinstance(self.memory, Unset):
            memory = UNSET
        elif isinstance(self.memory, GuestMemoryType0):
            memory = self.memory.to_dict()
        else:
            memory = self.memory

        node_build = self.node_build

        os: dict[str, Any] | None | Unset
        if isinstance(self.os, Unset):
            os = UNSET
        elif isinstance(self.os, GuestToolsOSType0):
            os = self.os.to_dict()
        else:
            os = self.os

        outdated = self.outdated

        reported_at: None | str | Unset
        if isinstance(self.reported_at, Unset):
            reported_at = UNSET
        else:
            reported_at = self.reported_at

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        status_since: None | str | Unset
        if isinstance(self.status_since, Unset):
            status_since = UNSET
        else:
            status_since = self.status_since

        updatable = self.updatable

        update: dict[str, Any] | None | Unset
        if isinstance(self.update, Unset):
            update = UNSET
        elif isinstance(self.update, GuestToolsUpdateType0):
            update = self.update.to_dict()
        else:
            update = self.update

        usage_reported_at: None | str | Unset
        if isinstance(self.usage_reported_at, Unset):
            usage_reported_at = UNSET
        else:
            usage_reported_at = self.usage_reported_at

        version = self.version

        windows_setup: dict[str, Any] | None | Unset
        if isinstance(self.windows_setup, Unset):
            windows_setup = UNSET
        elif isinstance(self.windows_setup, GuestToolsSetupType0):
            windows_setup = self.windows_setup.to_dict()
        else:
            windows_setup = self.windows_setup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if booted_at is not UNSET:
            field_dict["booted_at"] = booted_at
        if build is not UNSET:
            field_dict["build"] = build
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if domain is not UNSET:
            field_dict["domain"] = domain
        if file_systems is not UNSET:
            field_dict["file_systems"] = file_systems
        if ha_held_since is not UNSET:
            field_dict["ha_held_since"] = ha_held_since
        if ha_resets is not UNSET:
            field_dict["ha_resets"] = ha_resets
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if interfaces is not UNSET:
            field_dict["interfaces"] = interfaces
        if memory is not UNSET:
            field_dict["memory"] = memory
        if node_build is not UNSET:
            field_dict["node_build"] = node_build
        if os is not UNSET:
            field_dict["os"] = os
        if outdated is not UNSET:
            field_dict["outdated"] = outdated
        if reported_at is not UNSET:
            field_dict["reported_at"] = reported_at
        if status is not UNSET:
            field_dict["status"] = status
        if status_since is not UNSET:
            field_dict["status_since"] = status_since
        if updatable is not UNSET:
            field_dict["updatable"] = updatable
        if update is not UNSET:
            field_dict["update"] = update
        if usage_reported_at is not UNSET:
            field_dict["usage_reported_at"] = usage_reported_at
        if version is not UNSET:
            field_dict["version"] = version
        if windows_setup is not UNSET:
            field_dict["windows_setup"] = windows_setup

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.guest_file_system import GuestFileSystem
        from ..models.guest_memory_type_0 import GuestMemoryType0
        from ..models.guest_tools_interface import GuestToolsInterface
        from ..models.guest_tools_os_type_0 import GuestToolsOSType0
        from ..models.guest_tools_setup_type_0 import GuestToolsSetupType0
        from ..models.guest_tools_update_type_0 import GuestToolsUpdateType0

        d = dict(src_dict)

        def _parse_booted_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        booted_at = _parse_booted_at(d.pop("booted_at", UNSET))

        build = d.pop("build", UNSET)

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        domain = d.pop("domain", UNSET)

        _file_systems = d.pop("file_systems", UNSET)
        file_systems: list[GuestFileSystem] | Unset = UNSET
        if _file_systems is not UNSET:
            file_systems = []
            for file_systems_item_data in _file_systems:
                file_systems_item = GuestFileSystem.from_dict(file_systems_item_data)

                file_systems.append(file_systems_item)

        def _parse_ha_held_since(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ha_held_since = _parse_ha_held_since(d.pop("ha_held_since", UNSET))

        ha_resets = cast(list[str], d.pop("ha_resets", UNSET))

        hostname = d.pop("hostname", UNSET)

        _interfaces = d.pop("interfaces", UNSET)
        interfaces: list[GuestToolsInterface] | Unset = UNSET
        if _interfaces is not UNSET:
            interfaces = []
            for interfaces_item_data in _interfaces:
                interfaces_item = GuestToolsInterface.from_dict(interfaces_item_data)

                interfaces.append(interfaces_item)

        def _parse_memory(data: object) -> GuestMemoryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_guest_memory_type_0 = GuestMemoryType0.from_dict(data)

                return componentsschemas_guest_memory_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GuestMemoryType0 | None | Unset, data)

        memory = _parse_memory(d.pop("memory", UNSET))

        node_build = d.pop("node_build", UNSET)

        def _parse_os(data: object) -> GuestToolsOSType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_guest_tools_os_type_0 = GuestToolsOSType0.from_dict(data)

                return componentsschemas_guest_tools_os_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GuestToolsOSType0 | None | Unset, data)

        os = _parse_os(d.pop("os", UNSET))

        outdated = d.pop("outdated", UNSET)

        def _parse_reported_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reported_at = _parse_reported_at(d.pop("reported_at", UNSET))

        _status = d.pop("status", UNSET)
        status: GuestToolsStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = GuestToolsStatus(_status)

        def _parse_status_since(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_since = _parse_status_since(d.pop("status_since", UNSET))

        updatable = d.pop("updatable", UNSET)

        def _parse_update(data: object) -> GuestToolsUpdateType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_guest_tools_update_type_0 = GuestToolsUpdateType0.from_dict(data)

                return componentsschemas_guest_tools_update_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GuestToolsUpdateType0 | None | Unset, data)

        update = _parse_update(d.pop("update", UNSET))

        def _parse_usage_reported_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage_reported_at = _parse_usage_reported_at(d.pop("usage_reported_at", UNSET))

        version = d.pop("version", UNSET)

        def _parse_windows_setup(data: object) -> GuestToolsSetupType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_guest_tools_setup_type_0 = GuestToolsSetupType0.from_dict(data)

                return componentsschemas_guest_tools_setup_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GuestToolsSetupType0 | None | Unset, data)

        windows_setup = _parse_windows_setup(d.pop("windows_setup", UNSET))

        guest_tools = cls(
            booted_at=booted_at,
            build=build,
            capabilities=capabilities,
            domain=domain,
            file_systems=file_systems,
            ha_held_since=ha_held_since,
            ha_resets=ha_resets,
            hostname=hostname,
            interfaces=interfaces,
            memory=memory,
            node_build=node_build,
            os=os,
            outdated=outdated,
            reported_at=reported_at,
            status=status,
            status_since=status_since,
            updatable=updatable,
            update=update,
            usage_reported_at=usage_reported_at,
            version=version,
            windows_setup=windows_setup,
        )

        guest_tools.additional_properties = d
        return guest_tools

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
