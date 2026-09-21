[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Guida Algoritmi per la Gestione delle Collisioni Hash

La gestione delle collisioni nelle tabelle hash si suddivide principalmente in due approcci: l’indirizzamento aperto e il concatenamento.

### 1. Indirizzamento Aperto (Open Addressing)

In questo approccio, tutti gli elementi sono memorizzati direttamente nell’array principale della tabella di dimensione $m$. Ogni cella contiene al più un elemento. In caso di collisione, si applicano diverse strategie di ispezione (probing):

- **Ispezione Lineare (Linear Probing)**: Se la cella calcolata $h'(k)$ è occupata, si esamina la cella successiva a destra, riavvolgendo l’indice all’inizio della tabella se necessario. La formula è:
    
    $$
    h(k, i) = (h'(k) + i) \pmod m
    $$
    
- **Ispezione Quadratica (Quadratic Probing)**: I salti in caso di collisione seguono una progressione quadratica. La formula è:

Spesso si pone $c_1=0$ e $c_2=1$.
    
    $$
    h(k, i) = (h'(k) + c_1 i + c_2 i^2) \pmod m
    $$
    
- **Doppio Hashing (Double Hashing)**: La lunghezza del salto in caso di collisione è calcolata tramite una seconda funzione hash ausiliaria $h_2(k)$. La formula è:
    
    $$
    h(k, i) = (h_1(k) + i \cdot h_2(k)) \pmod m
    $$
    

*Nota sulla cancellazione*: In caso di cancellazione (`DELETE`) in una tabella ad indirizzamento aperto, non è possibile svuotare semplicemente la cella (per non interrompere la catena di ispezione per le ricerche future); occorre inserire un marcatore speciale (es. `DELETED`).

### 2. Concatenamento (Chaining)

In questo approccio, le caselle della tabella contengono puntatori a liste collegate (liste di trabocco). In caso di collisione, i nuovi elementi vengono inseriti in testa alla lista corrispondente all’indice calcolato.