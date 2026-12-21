"""Constants for the AstralPool Halo Cloud integration."""

from __future__ import annotations

DOMAIN = "astralpool_halo_cloud"

CONF_SERIAL_NUMBER = "serial_number"
CONF_USERNAME = "username"
CONF_PASSWORD = "password"
CONF_DEVICE_NAME = "device_name"
CONF_AREA_ID = "area_id"
CONF_TIME_DRIFT_THRESHOLD_MINUTES = "time_drift_threshold_minutes"

# Pool chlorine setpoint range (shared by the number and select entities).
POOL_CHLORINE_SETPOINT_MIN = 0
POOL_CHLORINE_SETPOINT_MAX = 8  # Set to match your Halo app's max (e.g. 8, 10, or 100)
POOL_CHLORINE_SETPOINT_STEP = 1

PLATFORMS = ["sensor", "binary_sensor", "select", "number", "button", "switch", "time"]


def default_device_name(serial_number: str | None) -> str:
    """Return the default Home Assistant device name for a Halo chlorinator."""
    if serial_number:
        return f"Halo {serial_number}"
    return "Halo Chlorinator"
