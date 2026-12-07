import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .client import ElevatorState, WallpadClient
from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

type WallpadConfigEntry = ConfigEntry[WallpadCoordinator]


class WallpadCoordinator(DataUpdateCoordinator[ElevatorState]):
    config_entry: WallpadConfigEntry

    def __init__(
        self,
        hass: HomeAssistant,
        entry: WallpadConfigEntry,
        client: WallpadClient,
        *,
        lobby_door: bool,
    ) -> None:
        super().__init__(hass, _LOGGER, config_entry=entry, name=DOMAIN)
        self.client = client
        self.lobby_door = lobby_door
        self.last_update_success = False

    @callback
    def handle_state(self, state: ElevatorState) -> None:
        self.async_set_updated_data(state)

    @callback
    def handle_disconnect(self) -> None:
        self.async_set_update_error(ConnectionError("the connection was lost"))
