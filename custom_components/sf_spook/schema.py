"""Schema for SF Spook Integration."""

import probatio

from homeassistant.const import ATTR_DEVICE_ID, ATTR_ENTITY_ID
import homeassistant.helpers.config_validation as cv

DEVICE_DELETE_SCHEMA = probatio.Schema(
    {
        probatio.Required(ATTR_DEVICE_ID): cv.string,
    }
)
ENTITY_DELETE_SCHEMA = probatio.Schema(
    {
        probatio.Required(ATTR_ENTITY_ID): cv.string,
    }
)
