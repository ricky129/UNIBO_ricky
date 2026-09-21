[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Logica Combinatoria e Programmazione Dinamica nel Subset Sum

Nell’algoritmo di programmazione dinamica per il problema del Subset Sum (o del Problema dello Zaino), l’analisi si basa sulla fattibilità combinatoria degli accoppiamenti piuttosto che sulla sola aritmetica.

### 1. Il ruolo di “nuova_somma”

La variabile `nuova_somma` (definita come `j + S[i]`) rappresenta il risultato aritmetico dell’addizione, ma a livello di programmazione serve come **indice della cella** dell’array o della tabella `p` che memorizza i sottoproblemi.

### 2. Il ruolo dei valori booleani

Mentre dal punto di vista aritmetico le somme sono sempre calcolabili (es. $3 + 10 = 13$), il valore booleano risponde alla domanda: **“È possibile costruire questa cifra a partire dai soli elementi disponibili nell’insieme?”**

Ad esempio, se l’insieme degli elementi disponibili è $S = \{2, 5\}$, l’array di supporto `p` che traccia la realizzabilità delle somme conterrà:
- `p[2] = Vero`
- `p[5] = Vero`
- `p[3] = Falso` (poiché non esiste alcuna combinazione di elementi in $S$ che produca 3)

Se si introduce un nuovo elemento $S[i] = 10$, per determinare se è possibile formare la somma 13:
- L’algoritmo verifica se è possibile formare il valore residuo: $13 - 10 = 3$.
- Bussa alla cella `p[3]` e rileva che è `Falso`.
- Di conseguenza, non è possibile formare la somma 13 con gli elementi correnti, quindi `p[13]` rimane `Falso`.

Se si vuole formare la somma 12:
- L’algoritmo verifica il valore residuo: $12 - 10 = 2$.
- Controlla `p[2]` e rileva che è `Vero` (la base esiste).
- Di conseguenza, `p[12]` viene aggiornato a `Vero`.

### In sintesi

Nella programmazione dinamica, le celle memorizzano la **fattibilità (esistenza di una combinazione valida)** dei sottoproblemi. I valori booleani impediscono di considerare realizzabili somme basate su addendi intermedi che non si possono effettivamente costruire.