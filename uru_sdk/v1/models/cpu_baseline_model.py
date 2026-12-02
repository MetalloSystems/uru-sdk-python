from enum import Enum


class CPUBaselineModel(str, Enum):
    BROADWELL = "Broadwell"
    BROADWELL_NOTSX = "Broadwell-noTSX"
    CASCADELAKE_SERVER = "Cascadelake-Server"
    CASCADELAKE_SERVER_NOTSX = "Cascadelake-Server-noTSX"
    COOPERLAKE = "Cooperlake"
    EPYC = "EPYC"
    EPYC_GENOA = "EPYC-Genoa"
    EPYC_MILAN = "EPYC-Milan"
    EPYC_ROME = "EPYC-Rome"
    GRANITERAPIDS = "GraniteRapids"
    HASWELL = "Haswell"
    HASWELL_NOTSX = "Haswell-noTSX"
    ICELAKE_SERVER = "Icelake-Server"
    ICELAKE_SERVER_NOTSX = "Icelake-Server-noTSX"
    IVYBRIDGE = "IvyBridge"
    SANDYBRIDGE = "SandyBridge"
    SAPPHIRERAPIDS = "SapphireRapids"
    SIERRAFOREST = "SierraForest"
    SKYLAKE_SERVER = "Skylake-Server"
    SKYLAKE_SERVER_NOTSX_IBRS = "Skylake-Server-noTSX-IBRS"

    def __str__(self) -> str:
        return str(self.value)
