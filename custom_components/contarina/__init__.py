import logging
import re
import urllib.request
import os
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.typing import ConfigType
from .const import DOMAIN, CONF_SECCO, CONF_UMIDO, CONF_CARTA, CONF_VPL, CONF_VEGETALE

_LOGGER = logging.getLogger(__name__)

PLATFORMS = ["button", "switch"]

def pulisci_ics_logic(hass: HomeAssistant, zona: int, options: dict):
    """
    Scarica e filtra il calendario in base alle opzioni scelte.
    """
    
    url_calendario = f"https://contarina.it/api/?query=genera_ics_calendari&zona={zona}&time=0700"
    
    # Se le opzioni sono vuote (prima configurazione), attiva tutto di default
    show_secco = options.get(CONF_SECCO, True)
    show_umido = options.get(CONF_UMIDO, True)
    show_carta = options.get(CONF_CARTA, True)
    show_vpl = options.get(CONF_VPL, True)
    show_vegetale = options.get(CONF_VEGETALE, True)

    _LOGGER.info(f"[{DOMAIN}] Aggiornamento. Filtri attivi -> Secco:{show_secco}, Umido:{show_umido}, Carta:{show_carta}, VPL:{show_vpl}, Veg:{show_vegetale}")

    try:
        # 1. DOWNLOAD
        with urllib.request.urlopen(url_calendario) as response:
            content = response.read().decode('utf-8')

        # 2. RILEVAMENTO NOME COMUNE
        match_nome = re.search(r'SUMMARY:\s*(.*?):\s', content, re.DOTALL)
        if match_nome:
            nome_grezzo = match_nome.group(1)
            nome_pulito = nome_grezzo.replace('\r', '').replace('\n', '').replace('  ', ' ').strip()
        else:
            nome_pulito = f"Zona_{zona}"

        # 3. PERCORSO FILE
        nome_file_url = nome_pulito.replace(" ", "_").replace("'", "").replace("\\", "")
        nome_file_finale = f"Calendario_{nome_file_url}.ics"
        output_path = hass.config.path("www", nome_file_finale)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        # 4. PULIZIA STANDARD (Rimuove "Comune: ")
        parts = nome_pulito.split()
        safe_parts = [re.escape(p) for p in parts]
        regex_prefix = r'SUMMARY:\s*' + r'(\r?\n\s)?\s*'.join(safe_parts) + r':\s?'
        content = re.sub(regex_prefix, 'SUMMARY:', content)

        # 5. FILTRAGGIO INTELLIGENTE - LOGICA ESCLUSIVA
        filters_map = {
            "Secco": show_secco,
            "Umido": show_umido,
            "Carta": show_carta,
            "VPL": show_vpl,
            "Vegetale": show_vegetale
        }

        keywords_disabilitate = [kw for kw, enabled in filters_map.items() if not enabled]

        if keywords_disabilitate:
            _LOGGER.info(f"[{DOMAIN}] Rimuovo: {', '.join(keywords_disabilitate)}")
            
            # Estrai intestazione del calendario
            header_match = re.search(r'(BEGIN:VCALENDAR.*?)(?=BEGIN:VEVENT)', content, re.DOTALL)
            header = header_match.group(1) if header_match else ""
            
            footer = "\nEND:VCALENDAR"
            
            # Estrai tutti gli eventi
            eventi = re.findall(r'(BEGIN:VEVENT.*?END:VEVENT)', content, re.DOTALL)
            
            eventi_filtrati = []
            for evento in eventi:
                evento_modificato = evento
                
                # Estrai la SUMMARY dell'evento
                summary_match = re.search(r'SUMMARY:(.*?)(?=\r?\n[A-Z])', evento_modificato, re.DOTALL)
                if summary_match:
                    summary_originale = summary_match.group(1)
                    summary = summary_originale.replace('\r\n ', '').replace('\n ', '').strip()
                    
                    # Rimuovi dalla SUMMARY tutte le keyword disabilitate
                    summary_pulita = summary
                    for keyword in keywords_disabilitate:
                        # Rimuove "keyword, " o ", keyword" o "keyword" se è da solo
                        summary_pulita = re.sub(rf'{re.escape(keyword)}\s*,\s*', '', summary_pulita, flags=re.IGNORECASE)
                        summary_pulita = re.sub(rf',\s*{re.escape(keyword)}', '', summary_pulita, flags=re.IGNORECASE)
                        summary_pulita = re.sub(rf'^{re.escape(keyword)}$', '', summary_pulita, flags=re.IGNORECASE)
                    
                    summary_pulita = summary_pulita.strip().strip(',').strip()
                    
                    # Se la SUMMARY è rimasta vuota o contiene solo spazi/virgole, scarta l'evento
                    if not summary_pulita or summary_pulita in [',', ', ', '  ']:
                        _LOGGER.debug(f"[{DOMAIN}] ✗ Rimosso (vuoto dopo filtro): {summary[:60]}")
                        continue
                    
                    # Sostituisci la SUMMARY nell'evento con quella pulita
                    # Trova l'intera riga SUMMARY (può essere multi-linea)
                    summary_full_match = re.search(r'(SUMMARY:.*?)(?=\r?\n[A-Z])', evento_modificato, re.DOTALL)
                    if summary_full_match:
                        evento_modificato = evento_modificato.replace(
                            summary_full_match.group(0),
                            f'SUMMARY:{summary_pulita}'
                        )
                    
                    eventi_filtrati.append(evento_modificato)
                    _LOGGER.debug(f"[{DOMAIN}] ✓ Mantenuto: {summary[:60]} → {summary_pulita[:60]}")
                else:
                    # Se non trova SUMMARY, mantieni l'evento per sicurezza
                    eventi_filtrati.append(evento_modificato)
                    _LOGGER.debug(f"[{DOMAIN}] ⚠ Mantenuto (no SUMMARY)")
            
            # Riassembla il calendario
            content = header + '\n'.join(eventi_filtrati) + footer
            
            _LOGGER.info(f"[{DOMAIN}] Risultato: {len(eventi_filtrati)}/{len(eventi)} eventi mantenuti")
        else:
            _LOGGER.info(f"[{DOMAIN}] Tutti i filtri attivi, nessuna modifica")



        # 6. PULIZIA FINALE FOOTER
        if "END:VCALENDAR" in content:
            content = content.split("END:VCALENDAR")[0] + "END:VCALENDAR"
        
        content = content.strip()

        # 7. SALVATAGGIO
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        _LOGGER.info(f"[{DOMAIN}] File salvato: {output_path}")

    except Exception as e:
        _LOGGER.error(f"[{DOMAIN}] Errore: {e}")

async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    return True

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entry.data

    async def update_logic():
        zona = entry.data.get("zona", 9)
        # Passiamo l'intero dizionario delle opzioni
        await hass.async_add_executor_job(pulisci_ics_logic, hass, zona, entry.options)

    async def handle_update_calendar(call: ServiceCall):
        await update_logic()

    hass.services.async_register(DOMAIN, "aggiorna", handle_update_calendar)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    
    # Listener per ricaricare se cambi opzioni
    entry.async_on_unload(entry.add_update_listener(async_reload_entry))
    
    # Se le opzioni sono appena state create/cambiate, esegue subito un aggiornamento del file
    if entry.options:
        await update_logic()

    return True

async def async_reload_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)