[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# La Logica Temporale nella Visita DFS

Nella visita in profondità (DFS) di un grafo, l’assegnazione dei tempi di scoperta ($dt$) e di fine visita ($ft$) di ciascun nodo avviene tramite un unico orologio globale che avanza ad ogni passo (scoperta o backtracking). I tempi non possono essere calcolati separando i rami dell’albero, bensì seguendo rigorosamente l’ordine cronologico delle visite.

### Tracciamento temporale della visita (Esempio)

Si consideri la visita DFS di un albero con radice A e figli C (a sinistra) ed E (a destra). Il nodo C ha a sua volta come figlio B, ed E ha come figlio F, che ha come figlio D.

1. **Inizio e discesa a sinistra:**
- Scoperta di A: `dt(A) = 1`
- Scoperta di C: `dt(C) = 2`
- Scoperta di B: `dt(B) = 3`
1. **Chiusura del ramo sinistro:**
- B non ha vicini inesplorati. L’orologio avanza e si registra la fine della visita per B: `ft(B) = 4`
- L’algoritmo ritorna a C. Anche C non ha altri vicini liberi. L’orologio avanza e si chiude C: `ft(C) = 5`
1. **Ritorno alla radice e discesa a destra:**
- L’algoritmo torna ad A (l’orologio segna 5). Poiché A ha un vicino libero (E), l’orologio avanza e si scopre E: `dt(E) = 6`
- Scoperta di F: `dt(F) = 7`
- Scoperta di D: `dt(D) = 8`
1. **Chiusura del ramo destro e fine della visita:**
- D non ha vicini inesplorati. Si registra la fine visita per D: `ft(D) = 9`
- Si torna a F, che si chiude: `ft(F) = 10`
- Si torna a E, che si chiude: `ft(E) = 11`
- Si torna ad A. Poiché tutti i vicini di A sono stati esplorati, si chiude la visita di A: `ft(A) = 12`

### Regola generale

Non bisogna dedurre i tempi a posteriori basandosi sulla forma finale dell’albero di visita. È necessario simulare l’algoritmo passo dopo passo:
- Ogni volta che si accede a un nodo non ancora visitato, si registra il tempo di scoperta (`dt`), incrementando l’orologio.
- Ogni volta che si effettua il backtracking da un nodo in cui non vi sono più strade disponibili, si registra il tempo di fine visita (`ft`), incrementando l’orologio.
- Il contatore globale viene incrementato di 1 per ogni singola operazione (scoperta o chiusura).