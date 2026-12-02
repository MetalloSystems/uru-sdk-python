from enum import Enum


class SummaryProblemKind(str, Enum):
    NODE_OFFLINE = "node_offline"
    NODE_REVERTED = "node_reverted"
    TASK_FAILED = "task_failed"
    VM_ERROR = "vm_error"
    VM_INACCESSIBLE = "vm_inaccessible"
    VM_NOT_RESPONDING = "vm_not_responding"

    def __str__(self) -> str:
        return str(self.value)
