import os

import uru_sdk
from uru_sdk.errors import NotFoundError
from uru_sdk.v1.api.vms import create_vm, delete_vm, get_vm
from uru_sdk.v1.models.create_vm_request import CreateVMRequest

with uru_sdk.connect(os.environ["URU_URL"], os.environ["URU_CLIENT_ID"], os.environ["URU_CLIENT_SECRET"]) as uru:
    ref = uru.call(create_vm.sync_detailed, body=CreateVMRequest(name="quickstart", vcpus=1, memory_mb=512))
    uru.wait_task(ref)

    vm = uru.call(get_vm.sync_detailed, ref.vm_id)
    print(vm.name, vm.status)

    uru.wait_task(uru.call(delete_vm.sync_detailed, ref.vm_id, delete_disks=True))

    try:
        uru.call(get_vm.sync_detailed, ref.vm_id)
        raise SystemExit("the VM is still there")
    except NotFoundError:
        print("quickstart deleted")
