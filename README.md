# Contarina Waste Calendar

🇮🇹 Integrazione per importare il calendario di raccolta rifiuti (ICS).

🇬🇧 Integration to import waste collection calendar (ICS).


# Calendario Contarina
Integrazione per Home Assistant che scarica il file .ics del calendario delle raccolte rifiuti del comune selezionato.
È possibile filtrare il tipo di raccolta e aggiornare il calendario in ogni momento.
È possibile anche avere più comuni contemporaneamente.



# Installazione:
Copiare la cartella `contarina` in `\config\custom_components\` o installare tramite HACS

Riavviare HA

Aggiungere integrazione "Calendario Contarina" 

<a href="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/integrazione01.jpg">
  <img src="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/integrazione01.jpg" width="300">
</a>

Selezionare il comune

<a href="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/integrazione02.jpg">
  <img src="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/integrazione02.jpg" width="300">
</a>


All'interno delle voci di integrazione, una per comune, premere il pulsante Aggiorna Calendario che scaricherà effettivamente il file .ics

Eventualmente filtrare le raccolte (ogni modifica richiede Aggiorna per ricreare il file .ics filtrato)

<a href="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/integrazione03.jpg">
  <img src="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/integrazione03.jpg" width="300">
</a>


Il file ics con come Calendario_Comune_scelto verrà salvato all'interno della cartella \config\www

![](https://github.com/gianlucaf81/calendario_contarina/blob/main/image/file_ics.JPG)


Usare [ical-sensor](https://github.com/tybritten/ical-sensor-homeassistant) per generare le entità selezionando il file .ics con l'indirizzo `http://IP_HOME_ASSISTANT:8123/local/file.ics`

<a href="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/ical01.JPG">
  <img src="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/ical01.JPG" width="300">
</a>
<a href="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/ical02.JPG">
  <img src="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/ical02.JPG" width="300">
</a>
<a href="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/ical03.JPG">
  <img src="https://github.com/gianlucaf81/calendario_contarina/blob/main/image/ical03.JPG" width="300">
</a>


Opzionale utilizzare una scheda Markdown per una visualizzazione dinamica come qui sotto. (richiede icone personalizzate allegate ed estensione [hass-custom_icons](https://github.com/thomasloven/hass-custom_icons)



![](https://github.com/gianlucaf81/calendario_contarina/blob/main/image/markdown.png)


Codice per scheda Markdown con bidone del secco VERDE: sostituire "treviso_centro_storico" con il nome assegnato ai sensori di iCal.

```
**Prossimi svuotamenti Contarina**
- - -
{% set settimana = ["Domenica", "Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato"] %} 
{% set gds = ( (now().isoweekday() + state_attr('sensor.ical_treviso_centro_storico_event_0', 'eta')) % 7 ) %} 
{{ settimana[gds] }} {{ ( as_timestamp(now()) + ((state_attr('sensor.ical_treviso_centro_storico_event_0', 'eta')) | float*24*3600)) | timestamp_custom("%d", True) }}: {{ state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary') }} {% if  'Carta' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= gold> <ha-icon icon="local:carta"> </ha-icon></font> {% endif %} {% if  'VPL' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= RoyalBlue> <ha-icon icon="local:vetro"></ha-icon></font> {% endif %} {% if  'Secco' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= green> <ha-icon icon="local:secco"></ha-icon></font> {% endif %} {% if  'Umido' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= Sienna><ha-icon icon="local:umido"></ha-icon></font> {% endif %}
{% set gds = ( (now().isoweekday() + state_attr('sensor.ical_treviso_centro_storico_event_1', 'eta')) % 7 ) %} 
{{ settimana[gds] }} {{ ( as_timestamp(now()) + ((state_attr('sensor.ical_treviso_centro_storico_event_1', 'eta')) | float*24*3600)) | timestamp_custom("%d", True) }}: {{ state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary') }} {% if  'Carta' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= gold> <ha-icon icon="local:carta"> </ha-icon></font> {% endif %} {% if  'VPL' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= RoyalBlue> <ha-icon icon="local:vetro"></ha-icon></font> {% endif %} {% if  'Secco' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= green> <ha-icon icon="local:secco"></ha-icon></font> {% endif %} {% if  'Umido' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= Sienna><ha-icon icon="local:umido"></ha-icon></font> {% endif %}
```

Codice per scheda Markdown con bidone del secco GRIGIO


```
**Prossimi svuotamenti Contarina**
- - -
{% set settimana = ["Domenica", "Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato"] %} 
{% set gds = ( (now().isoweekday() + state_attr('sensor.ical_treviso_centro_storico_event_0', 'eta')) % 7 ) %} 
{{ settimana[gds] }} {{ ( as_timestamp(now()) + ((state_attr('sensor.ical_treviso_centro_storico_event_0', 'eta')) | float*24*3600)) | timestamp_custom("%d", True) }}: {{ state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary') }} {% if  'Carta' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= gold> <ha-icon icon="local:carta"> </ha-icon></font> {% endif %} {% if  'VPL' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= RoyalBlue> <ha-icon icon="local:vetro"></ha-icon></font> {% endif %} {% if  'Secco' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= grey> <ha-icon icon="local:secco"></ha-icon></font> {% endif %} {% if  'Umido' in state_attr('sensor.ical_treviso_centro_storico_event_0', 'summary')  %} <font color= Sienna><ha-icon icon="local:umido"></ha-icon></font> {% endif %}
{% set gds = ( (now().isoweekday() + state_attr('sensor.ical_treviso_centro_storico_event_1', 'eta')) % 7 ) %} 
{{ settimana[gds] }} {{ ( as_timestamp(now()) + ((state_attr('sensor.ical_treviso_centro_storico_event_1', 'eta')) | float*24*3600)) | timestamp_custom("%d", True) }}: {{ state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary') }} {% if  'Carta' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= gold> <ha-icon icon="local:carta"> </ha-icon></font> {% endif %} {% if  'VPL' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= RoyalBlue> <ha-icon icon="local:vetro"></ha-icon></font> {% endif %} {% if  'Secco' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= grey> <ha-icon icon="local:secco"></ha-icon></font> {% endif %} {% if  'Umido' in state_attr('sensor.ical_treviso_centro_storico_event_1', 'summary')  %} <font color= Sienna><ha-icon icon="local:umido"></ha-icon></font> {% endif %}
```

