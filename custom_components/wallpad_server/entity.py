from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import WallpadCoordinator


def elevator_device(coordinator: WallpadCoordinator) -> DeviceInfo:
    return DeviceInfo(identifiers={(DOMAIN, coordinator.config_entry.entry_id)}, name="Elevator")


def lobby_door_device(coordinator: WallpadCoordinator) -> DeviceInfo:
    entry_id = coordinator.config_entry.entry_id
    return DeviceInfo(identifiers={(DOMAIN, f"{entry_id}_lobby_door")}, name="Lobby door")


class WallpadEntity(CoordinatorEntity[WallpadCoordinator]):
    _attr_has_entity_name = True

    def __init__(self, coordinator: WallpadCoordinator, key: str, device: DeviceInfo) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_{key}"
        self._attr_device_info = device
