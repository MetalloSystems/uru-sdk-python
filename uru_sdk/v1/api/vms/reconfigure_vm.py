from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.reconfigure_vm_request import ReconfigureVMRequest
from ...models.task_ref_envelope import TaskRefEnvelope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: ReconfigureVMRequest,
    include_system: bool | Unset = UNSET,
    delete_disks: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["include_system"] = include_system

    params["delete_disks"] = delete_disks

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/vms/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | TaskRefEnvelope | None:
    if response.status_code == 202:
        response_202 = TaskRefEnvelope.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | TaskRefEnvelope]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReconfigureVMRequest,
    include_system: bool | Unset = UNSET,
    delete_disks: bool | Unset = UNSET,
) -> Response[ErrorResponse | TaskRefEnvelope]:
    """Reconfigure VM

     A running VM takes the change live: with hotplug on, vCPUs and memory raised up to what its node
    has, the VM record's max_vcpus and max_memory_mb (memory in steps of 128 MiB, as far as its node has
    room), NICs and virtio/scsi disks added or removed, a disk grown, a CD-ROM's ISO changed or ejected,
    and cpu_limit_mhz or a disk's iops_limit and throughput_limit_mbs set or cleared. On a running VM
    anything else is a 409: lowering vCPUs or memory, raising them without hotplug or past its node,
    changing efi, tpm, secure_boot, video_model, nested_virtualization, hotplug or a NIC's model, and
    adding or removing a sata/ide disk or a CD-ROM drive. A setting left out (efi, tpm, secure_boot,
    nested_virtualization, hotplug, video_model, cpu_limit_mhz) keeps the VM's current value. Send false
    to turn one off, or a cpu_limit_mhz of 0 to remove the limit. disks is the VM's whole disk set, and
    interfaces its whole NIC set: leaving either out (or null) keeps every disk or NIC the VM has,
    written nowhere, and an empty list removes them all. A disk sent with its id is kept as that disk,
    and an id that is none of the VM's disks, or one sent twice, is a 422. A disk sent without an id is
    kept by its serial, disks sharing a serial in their order, and is otherwise new. A disk added takes
    a serial no other disk sent has (422). A kept disk's datastore, type or serial cannot change (422),
    and a disk taken over (volume_id) is sent without an id (422). A larger size_gb grows a volume disk,
    and 0 or none keeps its size. A kept disk sent without iops_limit or throughput_limit_mbs keeps its
    limit, and 0 removes it. A disk never shrinks and only a volume disk grows (422), and none grows
    while the VM has snapshots (409). A new disk or ISO, or a grown disk, must be on a datastore of the
    VM's cluster that its node has mounted (422). A file or block disk the VM has, from before they were
    retired, is kept only when sent back with the serial, type, source and read_only it has, in any
    state, and no file or block disk is added (422). An rbd disk added, or one whose image, rbd_* fields
    or read_only change, needs the node.passthrough privilege on the fleet (403). A change the running
    guest could not take after all is written for its next start, and the task ends with a warning
    naming it.

    Args:
        id (UUID):
        include_system (bool | Unset):
        delete_disks (bool | Unset):
        body (ReconfigureVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaskRefEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include_system=include_system,
        delete_disks=delete_disks,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReconfigureVMRequest,
    include_system: bool | Unset = UNSET,
    delete_disks: bool | Unset = UNSET,
) -> ErrorResponse | TaskRefEnvelope | None:
    """Reconfigure VM

     A running VM takes the change live: with hotplug on, vCPUs and memory raised up to what its node
    has, the VM record's max_vcpus and max_memory_mb (memory in steps of 128 MiB, as far as its node has
    room), NICs and virtio/scsi disks added or removed, a disk grown, a CD-ROM's ISO changed or ejected,
    and cpu_limit_mhz or a disk's iops_limit and throughput_limit_mbs set or cleared. On a running VM
    anything else is a 409: lowering vCPUs or memory, raising them without hotplug or past its node,
    changing efi, tpm, secure_boot, video_model, nested_virtualization, hotplug or a NIC's model, and
    adding or removing a sata/ide disk or a CD-ROM drive. A setting left out (efi, tpm, secure_boot,
    nested_virtualization, hotplug, video_model, cpu_limit_mhz) keeps the VM's current value. Send false
    to turn one off, or a cpu_limit_mhz of 0 to remove the limit. disks is the VM's whole disk set, and
    interfaces its whole NIC set: leaving either out (or null) keeps every disk or NIC the VM has,
    written nowhere, and an empty list removes them all. A disk sent with its id is kept as that disk,
    and an id that is none of the VM's disks, or one sent twice, is a 422. A disk sent without an id is
    kept by its serial, disks sharing a serial in their order, and is otherwise new. A disk added takes
    a serial no other disk sent has (422). A kept disk's datastore, type or serial cannot change (422),
    and a disk taken over (volume_id) is sent without an id (422). A larger size_gb grows a volume disk,
    and 0 or none keeps its size. A kept disk sent without iops_limit or throughput_limit_mbs keeps its
    limit, and 0 removes it. A disk never shrinks and only a volume disk grows (422), and none grows
    while the VM has snapshots (409). A new disk or ISO, or a grown disk, must be on a datastore of the
    VM's cluster that its node has mounted (422). A file or block disk the VM has, from before they were
    retired, is kept only when sent back with the serial, type, source and read_only it has, in any
    state, and no file or block disk is added (422). An rbd disk added, or one whose image, rbd_* fields
    or read_only change, needs the node.passthrough privilege on the fleet (403). A change the running
    guest could not take after all is written for its next start, and the task ends with a warning
    naming it.

    Args:
        id (UUID):
        include_system (bool | Unset):
        delete_disks (bool | Unset):
        body (ReconfigureVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaskRefEnvelope
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        include_system=include_system,
        delete_disks=delete_disks,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReconfigureVMRequest,
    include_system: bool | Unset = UNSET,
    delete_disks: bool | Unset = UNSET,
) -> Response[ErrorResponse | TaskRefEnvelope]:
    """Reconfigure VM

     A running VM takes the change live: with hotplug on, vCPUs and memory raised up to what its node
    has, the VM record's max_vcpus and max_memory_mb (memory in steps of 128 MiB, as far as its node has
    room), NICs and virtio/scsi disks added or removed, a disk grown, a CD-ROM's ISO changed or ejected,
    and cpu_limit_mhz or a disk's iops_limit and throughput_limit_mbs set or cleared. On a running VM
    anything else is a 409: lowering vCPUs or memory, raising them without hotplug or past its node,
    changing efi, tpm, secure_boot, video_model, nested_virtualization, hotplug or a NIC's model, and
    adding or removing a sata/ide disk or a CD-ROM drive. A setting left out (efi, tpm, secure_boot,
    nested_virtualization, hotplug, video_model, cpu_limit_mhz) keeps the VM's current value. Send false
    to turn one off, or a cpu_limit_mhz of 0 to remove the limit. disks is the VM's whole disk set, and
    interfaces its whole NIC set: leaving either out (or null) keeps every disk or NIC the VM has,
    written nowhere, and an empty list removes them all. A disk sent with its id is kept as that disk,
    and an id that is none of the VM's disks, or one sent twice, is a 422. A disk sent without an id is
    kept by its serial, disks sharing a serial in their order, and is otherwise new. A disk added takes
    a serial no other disk sent has (422). A kept disk's datastore, type or serial cannot change (422),
    and a disk taken over (volume_id) is sent without an id (422). A larger size_gb grows a volume disk,
    and 0 or none keeps its size. A kept disk sent without iops_limit or throughput_limit_mbs keeps its
    limit, and 0 removes it. A disk never shrinks and only a volume disk grows (422), and none grows
    while the VM has snapshots (409). A new disk or ISO, or a grown disk, must be on a datastore of the
    VM's cluster that its node has mounted (422). A file or block disk the VM has, from before they were
    retired, is kept only when sent back with the serial, type, source and read_only it has, in any
    state, and no file or block disk is added (422). An rbd disk added, or one whose image, rbd_* fields
    or read_only change, needs the node.passthrough privilege on the fleet (403). A change the running
    guest could not take after all is written for its next start, and the task ends with a warning
    naming it.

    Args:
        id (UUID):
        include_system (bool | Unset):
        delete_disks (bool | Unset):
        body (ReconfigureVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TaskRefEnvelope]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        include_system=include_system,
        delete_disks=delete_disks,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: ReconfigureVMRequest,
    include_system: bool | Unset = UNSET,
    delete_disks: bool | Unset = UNSET,
) -> ErrorResponse | TaskRefEnvelope | None:
    """Reconfigure VM

     A running VM takes the change live: with hotplug on, vCPUs and memory raised up to what its node
    has, the VM record's max_vcpus and max_memory_mb (memory in steps of 128 MiB, as far as its node has
    room), NICs and virtio/scsi disks added or removed, a disk grown, a CD-ROM's ISO changed or ejected,
    and cpu_limit_mhz or a disk's iops_limit and throughput_limit_mbs set or cleared. On a running VM
    anything else is a 409: lowering vCPUs or memory, raising them without hotplug or past its node,
    changing efi, tpm, secure_boot, video_model, nested_virtualization, hotplug or a NIC's model, and
    adding or removing a sata/ide disk or a CD-ROM drive. A setting left out (efi, tpm, secure_boot,
    nested_virtualization, hotplug, video_model, cpu_limit_mhz) keeps the VM's current value. Send false
    to turn one off, or a cpu_limit_mhz of 0 to remove the limit. disks is the VM's whole disk set, and
    interfaces its whole NIC set: leaving either out (or null) keeps every disk or NIC the VM has,
    written nowhere, and an empty list removes them all. A disk sent with its id is kept as that disk,
    and an id that is none of the VM's disks, or one sent twice, is a 422. A disk sent without an id is
    kept by its serial, disks sharing a serial in their order, and is otherwise new. A disk added takes
    a serial no other disk sent has (422). A kept disk's datastore, type or serial cannot change (422),
    and a disk taken over (volume_id) is sent without an id (422). A larger size_gb grows a volume disk,
    and 0 or none keeps its size. A kept disk sent without iops_limit or throughput_limit_mbs keeps its
    limit, and 0 removes it. A disk never shrinks and only a volume disk grows (422), and none grows
    while the VM has snapshots (409). A new disk or ISO, or a grown disk, must be on a datastore of the
    VM's cluster that its node has mounted (422). A file or block disk the VM has, from before they were
    retired, is kept only when sent back with the serial, type, source and read_only it has, in any
    state, and no file or block disk is added (422). An rbd disk added, or one whose image, rbd_* fields
    or read_only change, needs the node.passthrough privilege on the fleet (403). A change the running
    guest could not take after all is written for its next start, and the task ends with a warning
    naming it.

    Args:
        id (UUID):
        include_system (bool | Unset):
        delete_disks (bool | Unset):
        body (ReconfigureVMRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TaskRefEnvelope
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            include_system=include_system,
            delete_disks=delete_disks,
        )
    ).parsed
