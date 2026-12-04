"""Button platform for Schluter DITRA-HEAT."""

from __future__ import annotations

import logging

from homeassistant.components.button import ButtonEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import SchluterConfigEntry, SchluterDataUpdateCoordinator
from .entity import SchluterEntity

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: SchluterConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Schluter button entities from a config entry."""
    coordinator = entry.runtime_data

    async_add_entities(
        [SchluterRefreshButton(coordinator, device_id) for device_id in coordinator.data]
    )


class SchluterRefreshButton(SchluterEntity, ButtonEntity):
    """Button that forces an immediate poll of the Schluter cloud.

    The scheduled poll runs at SCAN_INTERVAL (300s, the minimum cadence Sinope
    asks integrators to respect), so a change made in the Schluter app can take
    that long to reach Home Assistant. This button fetches on demand instead of
    making everyone poll faster.
    """

    _attr_translation_key = "refresh"

    def __init__(self, coordinator: SchluterDataUpdateCoordinator, device_id: int) -> None:
        """Initialize the refresh button."""
        super().__init__(coordinator, device_id)
        self._attr_unique_id = f"{self._identifier}_refresh"

    async def async_press(self) -> None:
        """Refresh coordinator data now.

        Deliberately async_request_refresh() rather than async_refresh():
        the coordinator's debouncer runs the first press immediately but
        coalesces rapid repeat presses, so holding down the button cannot turn
        into a burst of API calls. The coordinator refreshes every device in
        one pass, so pressing this on any thermostat updates them all.
        """
        _LOGGER.debug("Manual refresh requested for device %s", self._device_id)
        await self.coordinator.async_request_refresh()
