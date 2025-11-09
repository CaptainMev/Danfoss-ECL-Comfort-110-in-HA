#/homeassistant/custom_components/danfoss/ecl110_service.py

import homeassistant.helpers.service

class Ecl110Service(homeassistant.helpers.service.Service):
    """Service to write to Modbus register 11174."""

    def __init__(self):
        super().__init__(DOMAIN, 'modbus_write_register_11174')

    def async_call(self, hass, service_call):
        value = service_call.data.get('value')
        hass.data[DOMAIN].write_register(11174, value)
