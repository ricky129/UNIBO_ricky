[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Rilevamento di Cicli nei Grafi tramite DFS a Tre Colori

Ecco un esempio in pseudocodice che implementa il metodo della marcatura a tre colori (Bianco, Grigio, Nero) per trovare un arco all’indietro e rilevare un ciclo in un grafo orientato.

*(Nota: sebbene l’uso della marcatura booleana `v.mark` e l’iterazione sui vicini `u.adjacents` siano mostrate esplicitamente nei tuoi lucidi per algoritmi come la BFS, lo pseudocodice specifico della DFS a tre colori non è stampato direttamente nei documenti forniti. Quello che segue è l’algoritmo informatico standard universale che traduce esattamente la teoria dei tempi di scoperta descritta in precedenza, e che potresti voler verificare sui tuoi appunti di teoria).*

```
function HAS-CYCLE(Grafo G) -> BOOL
 // 1. Inizializzazione: tutti i nodi partono inesplorati (Bianchi)
 for each v in G.V do
 v.color BOOL
 // 3. Nodo scoperto: lo apriamo colorandolo di Grigio
 u.color <- GREY

 // 4. Esploriamo tutti i vertici adiacenti
 for each v in u.adjacents do

 if v.color == GREY then
 // ARCO ALL'INDIETRO TROVATO!
 // 'v' è stato già scoperto ma la sua esplorazione non è finita.
 // Significa che 'v' è un antenato di 'u' e abbiamo chiuso un ciclo.
 return true

 else if v.color == WHITE then
 // Nodo nuovo, continuiamo a scendere in profondità ricorsivamente
 if DFS-VISIT(G, v) == true then
 return true

 // 5. Nodo chiuso: abbiamo esplorato tutti i rami che partono da 'u'
 u.color <- BLACK
 return false
```

### I passaggi chiave dell’algoritmo:

- **La funzione `HAS-CYCLE`**: Coordina l’esplorazione. Poiché in un grafo orientato potrebbero esserci nodi non raggiungibili da un singolo punto di partenza, il ciclo `for` principale assicura la visita di tutti i nodi del grafo, avviando `DFS-VISIT` per ogni nodo non ancora visitato (`WHITE`).
- **La transizione a `GREY`:** Appena l’esecuzione entra in un nodo, questo diventa Grigio. Rimarrà in questo stato per tutto il tempo in cui i suoi discendenti vengono esplorati dal *call stack* ricorsivo.
- **Il controllo vitale (`v.color == GREY`):** È il cuore del riconoscimento. Se l’algoritmo guarda un vicino e vede che è Grigio, sa per certo che sta cercando di tornare indietro verso un nodo la cui funzione `DFS-VISIT` è ancora in attesa di concludersi.
- **La transizione a `BLACK`:** Avviene rigorosamente alla fine. Se un vicino è già Nero, significa che è stato “visitato e archiviato” tramite un altro percorso in passato, e incrociarlo di nuovo non rappresenta un “ritorno al passato” (non è un ciclo), ma solo un *arco in avanti* o *arco trasversale*.