from homeassistant.components.button import ButtonEntity
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .client import WallpadError
from .const import (
    CONTROL_CALL_DOWN,
    CONTROL_CALL_UP,
    CONTROL_OPEN,
    ELEVATOR_FEATURE_ID,
    LOBBY_DOOR_FEATURE_ID,
)
from .coordinator import WallpadConfigEntry, WallpadCoordinator
from .entity import WallpadEntity, elevator_device, lobby_door_device


async def async_setup_entry(
    hass: HomeAssistant,
    entry: WallpadConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    coordinator = entry.runtime_data
    elevator = elevator_device(coordinator)
    buttons = [
        ControlButton(
            coordinator,
            "call_up",
            elevator,
            ELEVATOR_FEATURE_ID,
            CONTROL_CALL_UP,
            "mdi:arrow-up-bold",
        ),
        ControlButton(
            coordinator,
            "call_down",
            elevator,
            ELEVATOR_FEATURE_ID,
            CONTROL_CALL_DOWN,
            "mdi:arrow-down-bold",
        ),
    ]
    if coordinator.lobby_door:
        buttons.append(
            ControlButton(
                coordinator,
                "lobby_door_open",
                lobby_door_device(coordinator),
                LOBBY_DOOR_FEATURE_ID,
                CONTROL_OPEN,
                "mdi:door-open",
            )
        )
    async_add_entities(buttons)


class ControlButton(WallpadEntity, ButtonEntity):
    def __init__(
        self,
        coordinator: WallpadCoordinator,
        key: str,
        device: DeviceInfo,
        feature_id: str,
        control_id: str,
        icon: str,
    ) -> None:
        super().__init__(coordinator, key, device)
        self._feature_id = feature_id
        self._control_id = control_id
        self._attr_translation_key = key
        self._attr_icon = icon

    async def async_press(self) -> None:
        try:
            await self.coordinator.client.invoke(self._feature_id, self._control_id)
        except WallpadError as err:
            raise HomeAssistantError(str(err)) from err
