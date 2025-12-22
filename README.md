# Calendario Contarina
Integrazione per Home Assistant che scarica il file .ics con i calendario delle raccolte rifiuti del comune selezionato.
È possibile filtrare il tipo di raccolta e aggiornare il calendario in ogni momento.
È possibile anche avere più comuni contemporaneamente.

# Installazione:
Copiare la cartella `contarina` in `\config\custom_components\` o installare tramite HACS

Riavviare HA

Aggiungere integrazione "Calendario Contarina" 

Selezionare il comune

All'interno delle voci di integrazione, una per comune, premere il pulsante Aggiorna Calendario che scaricherà effettivamente il file .ics

Eventualmente filtrare le raccolte

Il file ics con come Calendario_Comune_scelto sarà all'interno della cartella \config\www

Usare [ical-sensor](https://github.com/tybritten/) per generare le entità selezionando il file .ics con l'indirizzo `http://IP_HOME_ASSISTANT:8123/local/file.ics`

Opzionale utilizzare una scheda Markdown per una visualizzazione dinamica come qui sotto. (richiede icone personalizzate allegate ed estensione [hass-custom_icons](https://github.com/thomasloven/hass-custom_icons)


# Contarina Waste Calendar

🇮🇹 Integrazione per importare il calendario di raccolta rifiuti (ICS).

🇬🇧 Integration to import waste collection calendar (ICS).
