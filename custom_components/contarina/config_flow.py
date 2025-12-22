import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import callback
from .const import DOMAIN, ZONE_MAP, CONF_SECCO, CONF_UMIDO, CONF_CARTA, CONF_VPL, CONF_VEGETALE

class ContarinaConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Gestisce il flusso di configurazione iniziale."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title=ZONE_MAP[user_input["zona"]], data=user_input)

        data_schema = vol.Schema({
            vol.Required("zona", default=9): vol.In(ZONE_MAP)
        })

        return self.async_show_form(step_id="user", data_schema=data_schema)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return ContarinaOptionsFlowHandler(config_entry)

class ContarinaOptionsFlowHandler(config_entries.OptionsFlow):
    """Gestisce il pannello 'Configura'."""

    def __init__(self, config_entry):
        self.config_entry = config_entry

    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        # Recupera i valori attuali (Default: True se non esistono ancora)
        options = self.config_entry.options
        
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema({
                vol.Optional(CONF_SECCO, default=options.get(CONF_SECCO, True)): bool,
                vol.Optional(CONF_UMIDO, default=options.get(CONF_UMIDO, True)): bool,
                vol.Optional(CONF_CARTA, default=options.get(CONF_CARTA, True)): bool,
                vol.Optional(CONF_VPL, default=options.get(CONF_VPL, True)): bool,
                vol.Optional(CONF_VEGETALE, default=options.get(CONF_VEGETALE, True)): bool,
            })
        )