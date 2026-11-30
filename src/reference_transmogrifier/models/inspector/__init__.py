from typing import List, Optional

from pydantic import BaseModel

from reference_transmogrifier.models.inspector import (
    dmi,
    extra_hardware,
    inventory,
    pci,
)


class PluginData(BaseModel):
    root_disk: Optional[dict] = None
    boot_interface: str
    configuration: dict
    pci_devices: List[pci.PciDevice]
    dmi: dmi.DMI
    numa_topology: dict
    all_interfaces: dict
    macs: List[str]
    local_gb: int
    extra: extra_hardware.InspectorExtraHardware

class InspectorResult(BaseModel):
    """Result via ironic, rather than inspector API"""
    inventory: inventory.Inventory
    plugin_data: PluginData