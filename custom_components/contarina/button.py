from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from . import pulisci_ics_logic
from .const import DOMAIN, ZONE_MAP

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([ContarinaUpdateButton(hass, entry)])

class ContarinaUpdateButton(ButtonEntity):
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry):
        self.hass = hass
        self.entry = entry
        zona_id = entry.data.get("zona", 9)
        nome_zona = ZONE_MAP.get(zona_id, f"Zona {zona_id}")
        
        self._attr_name = "Aggiorna Calendario"
        self._attr_unique_id = f"{DOMAIN}_{entry.entry_id}_update_button"
        self._attr_entity_picture = "/local/logo.png"
        
        self._attr_device_info = {
            "identifiers": {(DOMAIN, entry.entry_id)},
            "name": nome_zona,
            "manufacturer": "Contarina",
            "model": "Servizio ICS",
            "sw_version": "1.3.0", # Aggiorniamo versione
        }

    async def async_press(self) -> None:
        """Azione eseguita quando premi il pulsante."""
        zona = self.entry.data.get("zona", 9)
        options = self.entry.options
        
        # Passa options alla logica
        await self.hass.async_add_executor_job(pulisci_ics_logic, self.hass, zona, options)