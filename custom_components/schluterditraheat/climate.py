"""Climate platform for Schluter DITRA-HEAT."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.components.climate import (
    PRESET_AWAY,
    ClimateEntity,
    ClimateEntityFeature,
    HVACAction,
    HVACMode,
)
from homeassistant.const import ATTR_TEMPERATURE, UnitOfTemperature
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import SchluterConfigEntry, SchluterDataUpdateCoordinator
from .api import SchluterApiError
from .const import (
    ATTR_GROUP_NAME,
    MAX_TEMP_C,
    MIN_TEMP_C,
    MODE_AUTO,
    MODE_FROST_SAFE,
    MODE_MANUAL,
    MODE_OFF,
    OCCUPANCY_AWAY,
    OCCUPANCY_HOME,
    PRESET_FROST_PROTECTION,
    PRESET_NONE,
)
from .entity import SchluterEntity

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: SchluterConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Schluter climate entities from a config entry."""
    coordinator = entry.runtime_data

    # Create a climate entity for each thermostat
    entities = [SchluterThermostat(coordinator, device_id) for device_id in coordinator.data]

    async_add_entities(entities)


class SchluterThermostat(SchluterEntity, ClimateEntity):
    """Representation of a Schluter DITRA-HEAT thermostat."""

    # This entity names itself ("Master Bath Floor Heat") rather than being
    # named after the device it belongs to, so it opts out of the base's
    # has_entity_name. Flipping this would rename existing entities.
    _attr_has_entity_name = False

    _attr_native_temperature_unit = UnitOfTemperature.CELSIUS
    _attr_supported_features = (
        ClimateEntityFeature.TARGET_TEMPERATURE
        | ClimateEntityFeature.TURN_OFF
        | ClimateEntityFeature.TURN_ON
        | ClimateEntityFeature.PRESET_MODE
    )
    _attr_hvac_modes = [HVACMode.HEAT, HVACMode.OFF, HVACMode.AUTO]
    _attr_preset_modes = [PRESET_NONE, PRESET_AWAY, PRESET_FROST_PROTECTION]

    def __init__(self, coordinator: SchluterDataUpdateCoordinator, device_id: int) -> None:
        """Initialize the thermostat."""
        super().__init__(coordinator, device_id)

        # Set unique ID based on device identifier
        self._attr_unique_id = self._identifier

    def _get_display_name(self, thermostat: dict[str, Any]) -> str:
        """Get a user-friendly display name for the thermostat."""
        # Prefer group (room) name, fallback to device name
        if thermostat.get("group_name"):
            return f"{thermostat['group_name']} Floor Heat"
        return thermostat.get("name", f"Thermostat {self._device_id}")

    @property
    def name(self) -> str:
        """Return the name of the thermostat."""
        return self._get_display_name(self._thermostat)

    @property
    def native_current_temperature(self) -> float | None:
        """Return the current temperature."""
        thermostat = self.coordinator.data.get(self._device_id, {})
        return thermostat.get("current_temperature")

    @property
    def native_target_temperature(self) -> float | None:
        """Return the target temperature."""
        thermostat = self.coordinator.data.get(self._device_id, {})
        return thermostat.get("target_temperature")

    @property
    def hvac_mode(self) -> HVACMode:
        """Return current HVAC mode."""
        thermostat = self.coordinator.data.get(self._device_id, {})
        mode = thermostat.get("mode")

        if mode == MODE_OFF:
            return HVACMode.OFF
        if mode == MODE_AUTO:
            return HVACMode.AUTO
        # Default to HEAT for any other mode (manual/bypass)
        return HVACMode.HEAT

    @property
    def hvac_action(self) -> HVACAction:
        """Return current HVAC action."""
        thermostat = self.coordinator.data.get(self._device_id, {})
        heating_percent = thermostat.get("heating_percent", 0)

        if self.hvac_mode == HVACMode.OFF:
            return HVACAction.OFF

        # If heating output > 0, we're actively heating
        if heating_percent > 0:
            return HVACAction.HEATING

        return HVACAction.IDLE

    @property
    def preset_mode(self) -> str | None:
        """Return current preset mode."""
        thermostat = self._thermostat
        if thermostat.get("occupancy_mode") == OCCUPANCY_AWAY:
            return PRESET_AWAY
        mode = thermostat.get("mode")
        if mode == MODE_FROST_SAFE:
            return PRESET_FROST_PROTECTION
        if mode in (MODE_MANUAL, MODE_AUTO, MODE_OFF):
            return PRESET_NONE
        return None

    @property
    def min_temp(self) -> float:
        """Return the thermostat's configured minimum setpoint."""
        value = self._thermostat.get("min_temp")
        return MIN_TEMP_C if value is None else value

    @property
    def max_temp(self) -> float:
        """Return the thermostat's configured maximum setpoint."""
        value = self._thermostat.get("max_temp")
        return MAX_TEMP_C if value is None else value

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return additional state attributes.

        State attributes are written to recorder history and shown wherever the
        state is shared, so they must not carry identifying data: the serial
        number is on the device page, and location names are often addresses.
        """
        thermostat = self._thermostat
        return {
            ATTR_GROUP_NAME: thermostat.get("group_name"),
            "air_floor_mode": thermostat.get("air_floor_mode"),
        }

    async def async_set_temperature(self, **kwargs: Any) -> None:
        """Set new target temperature."""
        if (temperature := kwargs.get(ATTR_TEMPERATURE)) is None:
            return

        try:
            await self.coordinator.api.set_temperature(self._device_id, temperature)
        except SchluterApiError as err:
            raise HomeAssistantError(f"Failed to set temperature: {err}") from err

        # Optimistic update — push new value to UI immediately
        if self._device_id in self.coordinator.data:
            self.coordinator.data[self._device_id]["target_temperature"] = temperature
            self.async_write_ha_state()

        await self.coordinator.async_request_refresh()

    async def async_set_hvac_mode(self, hvac_mode: HVACMode) -> None:
        """Set new HVAC mode."""
        if hvac_mode == HVACMode.OFF:
            mode = MODE_OFF
        elif hvac_mode == HVACMode.AUTO:
            mode = MODE_AUTO
        elif hvac_mode == HVACMode.HEAT:
            mode = MODE_MANUAL
        else:
            _LOGGER.error("Unsupported HVAC mode: %s", hvac_mode)
            return

        try:
            await self.coordinator.api.set_mode(self._device_id, mode)
        except SchluterApiError as err:
            raise HomeAssistantError(f"Failed to set HVAC mode: {err}") from err

        # Optimistic update — push new value to UI immediately
        if self._device_id in self.coordinator.data:
            self.coordinator.data[self._device_id]["mode"] = mode
            self.async_write_ha_state()

        await self.coordinator.async_request_refresh()

    async def async_set_preset_mode(self, preset_mode: str) -> None:
        """Set new preset mode.

        Away is occupancy and Frost protection is a setpoint mode, which the
        thermostat tracks separately; each preset sets both so only one is
        active. Leaving Away never turns heating on by itself.
        """
        thermostat = self._thermostat
        away = thermostat.get("occupancy_mode") == OCCUPANCY_AWAY
        frost = thermostat.get("mode") == MODE_FROST_SAFE
        occupancy: str | None
        mode: str | None

        if preset_mode == PRESET_AWAY:
            occupancy, mode = OCCUPANCY_AWAY, None
        elif preset_mode == PRESET_FROST_PROTECTION:
            occupancy, mode = (OCCUPANCY_HOME if away else None), MODE_FROST_SAFE
        elif preset_mode == PRESET_NONE:
            occupancy, mode = (OCCUPANCY_HOME if away else None), (MODE_MANUAL if frost else None)
        else:
            _LOGGER.error("Unsupported preset mode: %s", preset_mode)
            return

        try:
            if occupancy is not None:
                await self.coordinator.api.set_occupancy(self._device_id, occupancy)
            if mode is not None:
                await self.coordinator.api.set_mode(self._device_id, mode)
        except SchluterApiError as err:
            # A preset can take two writes; if the second fails the first may
            # already have applied, so re-read the thermostat before reporting.
            await self.coordinator.async_request_refresh()
            raise HomeAssistantError(f"Failed to set preset mode: {err}") from err

        if self._device_id in self.coordinator.data:
            if occupancy is not None:
                self.coordinator.data[self._device_id]["occupancy_mode"] = occupancy
            if mode is not None:
                self.coordinator.data[self._device_id]["mode"] = mode
            self.async_write_ha_state()

        await self.coordinator.async_request_refresh()
