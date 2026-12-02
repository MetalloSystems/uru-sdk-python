from enum import Enum


class DatastoreTaskType(str, Enum):
    DATASTORE_CREATE = "datastore.create"
    DATASTORE_DELETE = "datastore.delete"
    DATASTORE_DISKS_ADD = "datastore.disks.add"
    DATASTORE_DISK_REPLACE = "datastore.disk.replace"
    DATASTORE_GROW = "datastore.grow"
    DATASTORE_IMPORT = "datastore.import"
    DATASTORE_LEFTOVER_WIPE = "datastore.leftover.wipe"
    DATASTORE_VOLUME_CREATE = "datastore.volume.create"
    DATASTORE_VOLUME_DELETE = "datastore.volume.delete"
    DATASTORE_VOLUME_FILL = "datastore.volume.fill"
    DATASTORE_VOLUME_FLATTEN = "datastore.volume.flatten"

    def __str__(self) -> str:
        return str(self.value)
