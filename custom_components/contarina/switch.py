from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from .const import DOMAIN, ZONE_MAP, CONF_SECCO, CONF_UMIDO, CONF_CARTA, CONF_VPL, CONF_VEGETALE

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback):
    """Setup degli switch per ogni tipo di rifiuto."""
    
    switches = [
        ContarinaRifiutoSwitch(hass, entry, CONF_SECCO, "Secco", "mdi:trash-can"),
        ContarinaRifiutoSwitch(hass, entry, CONF_UMIDO, "Umido", "mdi:food-apple"),
        ContarinaRifiutoSwitch(hass, entry, CONF_CARTA, "Carta", "mdi:newspaper"),
        ContarinaRifiutoSwitch(hass, entry, CONF_VPL, "VPL", "mdi:bottle-soda"),
        ContarinaRifiutoSwitch(hass, entry, CONF_VEGETALE, "Vegetale", "mdi:leaf"),
    ]
    
    async_add_entities(switches)

class ContarinaRifiutoSwitch(SwitchEntity):
    """Switch per abilitare/disabilitare un tipo di rifiuto."""
    
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry, conf_key: str, nome: str, icona: str):
        self.hass = hass
        self.entry = entry
        self._conf_key = conf_key
        self._nome = nome
        
        zona_id = entry.data.get("zona", 9)
        nome_zona = ZONE_MAP.get(zona_id, f"Zona {zona_id}")
        
        self._attr_name = f"Filtro {nome}"
        self._attr_unique_id = f"{DOMAIN}_{entry.entry_id}_{conf_key}"
        self._attr_icon = icona
        
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
            "name": nome_zona,
            "manufacturer": "Contarina",
            "model": "Servizio ICS",
            "sw_version": "1.3.1",
        }
    
    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self.async_on_remove(self.entry.add_update_listener(self._async_options_updated))

    async def _async_options_updated(self, _hass: HomeAssistant, _entry: ConfigEntry) -> None:
        self.async_write_ha_state()

    @property
    def is_on(self) -> bool:
        """Ritorna True se il filtro è attivo."""
        return self.entry.options.get(self._conf_key, True)
    
    async def async_turn_on(self, **kwargs):
        """Attiva il filtro."""
        new_options = dict(self.entry.options)
        new_options[self._conf_key] = True
        self.hass.config_entries.async_update_entry(self.entry, options=new_options)
        self.async_write_ha_state()
    
    async def async_turn_off(self, **kwargs):
        """Disattiva il filtro."""
        new_options = dict(self.entry.options)
        new_options[self._conf_key] = False
        self.hass.config_entries.async_update_entry(self.entry, options=new_options)
        self.async_write_ha_state()