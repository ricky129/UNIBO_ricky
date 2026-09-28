# Mappa cliccabile
La logica degli elementi cliccabili sulla mappa all'interno di SlideViewer.tsx è suddivisa in 5 fasi principali a livello di codice:
  ──────
  ### 1. Risoluzione delle coordinate dell'opera (getItemMapPosition)
  Prima di poter posizionare un'opera sulla mappa, il sistema deve calcolarne coordinate percentuali (x, y) e numero del piano:

    export const getItemMapPosition = (item: any): { x: number; y: number; piano: number } | null => {
      // 1. Coordinate esplicite nel documento (es. da MongoDB o items.json)
      if (item?.coordinate_mappa?.x !== undefined && item?.coordinate_mappa?.y !== undefined) {
        return {
          x: Number(item.coordinate_mappa.x),
          y: Number(item.coordinate_mappa.y),
          piano: item.piano !== undefined && item.piano !== null ? Number(item.piano) : 1
        };
      }
    
      // 2. Fallback per id opera (DEFAULT_MAP_COORDINATES)
      const byId = DEFAULT_MAP_COORDINATES[item?.item_id || item?.id];
      if (byId) return byId;
    
      // 3. Fallback per sala generica (ROOM_MAP_COORDINATES)
      const sala = item?.sala_id || item?.details?.sala_id;
      if (sala && ROOM_MAP_COORDINATES[sala]) {
        return ROOM_MAP_COORDINATES[sala];
      }
    
      return null;
    };

  Se l'opera non ha coordinate valide, la funzione ritorna null e l'opera viene esclusa dai pin della mappa.
  ──────
  ### 2. Filtraggio per piano attivo (itemsOnFloor)

  All'interno del componente, un hook useMemo estrae tutte le opere appartenenti al piano visualizzato in quel momento (activeFloor), differenziando la logica tra tour libero e visita guidata:

  • Tour Libero (visitId === 'free'): itera su allMuseumItems (l'elenco di tutte le opere del museo scaricate dall'API). Per ogni opera chiama getItemMapPosition: se piano === activeFloor, la mappa crea un'istanza di MapPinItem.
  • Visita Guidata: itera sulle tappe del percorso (visitaData.tappe), unisce le informazioni anagrafiche dell'opera e include l'attributo orderNumber = idx + 1 (il numero progressivo della tappa, es. 1, 2, 3...) e lo stato
  isCurrent (se coincide con la tappa attuale).
  ──────
  ### 3. Clustering per vicinanza geografica (groupItemsIntoHotspots)

  Se più opere si trovano nella stessa stanza o a coordinate molto vicine, sovrapporle renderebbe i pin illeggibili e non cliccabili. Viene quindi applicato un algoritmo di clustering basato sulla distanza euclidea percentuale
  con ricalcolo del baricentro (centroid):
    export const groupItemsIntoHotspots = (items: MapPinItem[], threshold: number = 1.8): MapHotspot[] => {
      const hotspots: MapHotspot[] = [];
    
      // Ordinamento deterministico per stabilita visiva
      const sortedItems = [...items].sort((a, b) => {
        if (a.orderNumber !== undefined && b.orderNumber !== undefined) {
          return a.orderNumber - b.orderNumber;
        }
        return a.item_id.localeCompare(b.item_id);
      });
    
      sortedItems.forEach((item) => {
        // Calcolo della distanza euclidea con la soglia di default (1.8% della mappa)
        const found = hotspots.find((h) => Math.hypot(h.x - item.x, h.y - item.y) <= threshold);
        if (found) {
          found.items.push(item);
          // Ricalcolo del baricentro medio dell'hotspot
          found.x = Number((found.items.reduce((acc, it) => acc + it.x, 0) / found.items.length).toFixed(2));
          found.y = Number((found.items.reduce((acc, it) => acc + it.y, 0) / found.items.length).toFixed(2));
          if (item.isCurrent) found.isCurrent = true;
          if (item.orderNumber !== undefined && !found.orderNumbers.includes(item.orderNumber)) {
            found.orderNumbers.push(item.orderNumber);
            found.orderNumbers.sort((a, b) => a - b);
          }
        } else {
          hotspots.push({
            id: item.item_id,
            x: item.x,
            y: item.y,
            items: [item],
            isCurrent: Boolean(item.isCurrent),
            orderNumbers: item.orderNumber !== undefined ? [item.orderNumber] : []
          });
        }
      });
    
      return hotspots;
    };
  ──────
  ### 4. Rendering e interazione dei pin sulla mappa

  Nel JSX di FullscreenMapModal, ciascun hotspot viene posizionato in coordinate percentuali assolute rispetto all'immagine della mappa:

    <div
      key={hotspot.id}
      className={`map-artwork-pin ${hotspot.isCurrent ? 'is-current' : ''} ${isMultiple ? 'has-multiple' : ''}`}
      style={{
        left: `${hotspot.x}%`,
        top: `${hotspot.y}%`
      }}
      onClick={(e) => {
        e.stopPropagation();
        if (isMultiple) {
          // Piu opere nello stesso punto: apre il menu di selezione
          setSelectedHotspot(hotspot);
        } else {
          // Opera singola: seleziona direttamente l'opera
          handlePinClick(e, singleItem);
        }
      }}
    >

  #### A. Protezione contro trascinamento / Pan

  Per impedire che il rilascio del mouse dopo aver fatto "pan" (trascinamento per muovere la mappa ingrandita) venga scambiato per un click su un pin, i pointer handlers calcolano la distanza percorsa (dragDistanceRef.current =
  Math.hypot(dx, dy)). Se la distanza supera 12 pixel, il flag hasDraggedRef viene impostato su true e l'evento click viene ignorato.

  #### B. Pin singolo vs Pin multiplo

  • Pin Singolo: mostra il numero della tappa (in tour guidato) o un indicatore circolare, oltre a un tooltip al passaggio del mouse con titolo e autore dell'opera.
  • Pin Multiplo (has-multiple): mostra un badge con il conteggio delle opere raggruppate (es. "2") o l'intervallo di tappe (es. "1,2"). Al click, non seleziona subito un'opera ma imposta selectedHotspot(hotspot).

  #### C. Menu a comparsa per hotspot multipli (hotspot-menu-card)

  Quando selectedHotspot non è nullo, viene renderizzato un menu modale che elenca tutte le opere presenti in quella sala, ciascuna con:

  • Miniatura dell'opera (HotspotMenuThumbnail)
  • Titolo e autore
  • Badge di tappa e badge "In corso" (se l'utente si trova già lì)
  ──────
  ### 5. Selezione e navigazione (handleSelectArtworkFromMap)

  Quando l'utente clicca su un pin singolo o sceglie un'opera dal menu di un hotspot multiplo, viene invocata la callback passata da SlideViewer.tsx:

    const handleSelectArtworkFromMap = useCallback((itemId: string, orderIndex?: number) => {
      setIsMapModalOpen(false); // Chiude la modale della mappa

      if (visitId === 'free') {
        // Nel tour libero carica la scheda completa dell'opera e avvia l'audioguida
        const idx = tappeIds.indexOf(itemId);
        if (idx >= 0) setIndiceTappa(idx);
        caricaDettagliItem(itemId, undefined, true);
      } else if (orderIndex !== undefined && orderIndex >= 0) {
        // Nella visita guidata naviga alla tappa corrispondente nel percorso
        vaiATappa(orderIndex);
      } else {
        const idx = tappeIds.indexOf(itemId);
        if (idx >= 0) {
          vaiATappa(idx);
        } else {
          caricaDettagliItem(itemId, undefined, true);
        }
      }
    }, [visitId, tappeIds, vaiATappa, caricaDettagliItem]);

  La mappa viene chiusa e l'interfaccia principale carica immediatamente l'opera selezionata, aggiornando audio, testo e immagini.