# Mappa cliccabile
### 1. Raccolta degli elementi (Visita vs Esplorazione Libera)

  La lista delle opere da posizionare dipende dalla modalità:
  
  - Visita guidata: vengono selezionate esclusivamente le opere che fanno parte delle tappe della visita (visitaData.tappe), associando a ciascuna il rispettivo numero di tappa (es. Tappa 1, Tappa 2);
  - Esplorazione libera: vengono recuperate tutte le opere registrate per quel museo (museumItems), rendendole tutte esplorabili liberamente.
  ──────
### 2. Risoluzione delle coordinate e filtro per piano

  Per ogni opera da visualizzare:

  3. Recupero posizione: il sistema determina la percentuale (x, y) e il piano (0, 1, 2) leggendo in ordine di priorità:
      - Il campo coordinate_mappa salvato direttamente sull'opera nel database;
      - Il dizionario predefinito DEFAULT_MAP_COORDINATES basato sul codice Q dell'opera (item_id);
      - Il dizionario di sala ROOM_MAP_COORDINATES basato sulla sala (sala_id).
  4. Filtro del piano: vengono renderizzati sulla mappa solo i pin il cui piano corrisponde a quello correntemente selezionato dall'utente sul selettore (activeFloor).
  ──────
### 3. Raggruppamento per prossimità (Clustering Hotspot)

  Spesso più opere si trovano nella stessa stanza o a brevissima distanza l'una dall'altra (ad esempio nella Cappella Sistina o nelle Stanze di Raffaello):

  - La funzione groupItemsIntoHotspots calcola la distanza euclidea tra i punti: se due o più opere si trovano entro un raggio ristretto (soglia di circa 3.8% della mappa), vengono fuse in un unico Hotspot multiplo;
  - L'hotspot mostra l'icona circolare dell'opera principale e un badge numerico (es. +1, +2) con stile visivo dedicato per segnalare la presenza di più opere.
  ──────
### 4. Comportamento al Click

  - Caso 1: Hotspot con singola opera:
	- In visita guidata: il clic invoca vaiATappa(indiceTappa), portando istantaneamente il visualizzatore alla slide corrispondente e aggiornando audio, testo e controlli;
	- In esplorazione libera: il clic invoca caricaDettagliItem(item_id), caricando la scheda approfondita dell'opera selezionata.
- Caso 2: Hotspot multiplo (più opere nello stesso punto):
	- Il clic apre un menu a comparsa (scheda popover) direttamente sopra l'hotspot.
	- La scheda elenca tutte le opere presenti in quell'area, mostrando miniatura, titolo, autore, numero di tappa ed eventuale etichetta In corso.
	- L'utente seleziona l'opera desiderata e viene indirizzato alla relativa slide o scheda.

  ──────
### 5. Hover e interazione con la mappa

  • Tooltip al passaggio del mouse: passando il cursore su un cerchio appare un box informativo leggero con titolo e autore.
  • Inibizione del drag: quando la mappa si trova al livello di zoom base (1x), lo spostamento/pan è disattivato per non interferire con la navigazione; il drag si attiva solo quando l'utente ingrandisce la mappa con lo zoom per
  muoversi nei dettagli.
