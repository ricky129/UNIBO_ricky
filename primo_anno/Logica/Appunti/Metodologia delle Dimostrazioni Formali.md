[[UNIBO_ricky/primo_anno/Logica/Appunti/Esame Logica per l’Informatica|← Esame Logica per l’Informatica]]

### 1. Quando usare la doppia equivalenza? (Uguaglianza `=` vs Coimplicazione `↔`)

**Non devi mai usare la doppia equivalenza per dimostrare un'uguaglianza (`=`), nemmeno se i valori restituiti fossero dei booleani.**

C'è una differenza fondamentale e rigorosa nella sintassi della logica:

- **L'uguaglianza (`=`)** si applica ai **termini**, ovvero oggetti che vengono calcolati (numeri naturali, liste, ma anche i valori booleani `tt` e `ff`). Se un teorema ti chiede di dimostrare `espr1 = esp2`, la dimostrazione si fa espandendo le funzioni, facendo i calcoli e arrivando a far combaciare i due lati per la **proprietà riflessiva dell'uguaglianza**.
- **La doppia equivalenza o coimplicazione (`↔` o `⇔`)** si applica **solo alle formule logiche** (le proposizioni, o predicati, che non si calcolano ma che "valgono o non valgono" a livello logico).

Se il tuo teorema avesse detto `P(x) ↔ Q(y)`, dove `P` e `Q` sono due predicati logici, allora sì: avresti dovuto dimostrare la doppia implicazione usando il comando `we split the proof` e aprendo le due sotto-prove `P(x) ⇒ Q(y)` e `Q(y) ⇒ P(x)`.

Ma se due funzioni restituiscono un booleano (es. `f(x) = g(x)` dove entrambe tornano `tt` o `ff`), si tratta di valori calcolabili. In quel caso, per verificare l'uguaglianza, ti basta calcolare i due lati e vedere se arrivi a `tt = tt` oppure `ff = ff` (ovvio per la proprietà riflessiva), senza sdoppiare la prova in due implicazioni.

### 2. In che ordine procedere e perché?

L'ordine in cui si smonta una dimostrazione non è mai casuale, ma è dettato dalla **struttura dell'enunciato** e da **come sono state definite le funzioni**.
Ecco l'ordine mentale (e pratico) esatto che devi seguire per l'esercizio in questione e per tutti quelli simili:

**Fase 1: Induzione strutturale sulla variabile (L)**
L'enunciato inizia quasi sempre con un `∀` su una struttura dati (es. `∀L. len(L) = ...`). Per togliere quel "per ogni", devi usare il principio di **induzione strutturale** su quella variabile. Questo ti obbliga a dividere il problema nei due casi che costruiscono la lista:

- Il caso base `[]`
- Il caso ricorsivo `x::L` (dove ottieni in regalo l'Ipotesi Induttiva per `L`).

**Fase 2: Espansione delle definizioni (calcolo)**
Una volta che ti trovi nel caso `x::L`, il tuo obiettivo contiene chiamate di funzione come `filter(x::L, f)`. Per andare avanti, devi calcolarle. Sostituisci la chiamata di funzione con la sua definizione formale fornita dal testo dell'esercizio.
Espandendo `filter`, essa farà apparire un blocco `if f(x) then ... else ...`.

**Fase 3: Procedere per casi sulla guardia dell'If (f(x))**
A questo punto sei "bloccato". Hai un'equazione con un `if` di mezzo, e la matematica non può procedere finché non sai quale ramo prendere. Qual è la guardia di quell'`if`? È il booleano restituito da `f(x)`.
Pertanto, **devi procedere per casi su `f(x)`**. Analizzi cosa succede se:

- `f(x) = tt` (prendi il ramo *then*)
- `f(x) = ff` (prendi il ramo *else*)
(Come visto, se il testo ti dice che `g(x)` è il negato di `f(x)`, in questi casi saprai automaticamente anche quanto vale la guardia di `g(x)` e risolverai due `if` al prezzo di uno).

**Fase 4: Uso dell'Ipotesi Induttiva e conclusione**
Ora che hai eliminato gli `if` scegliendo i rami corretti, l'equazione è diventata una normale espressione algebrica (es. `1 + len(L) = 1 + (len(filter(L,f)) + len(filter(L,g)))`).
Ora, e **solo ora**, puoi guardare la tua espressione e notare che una parte di essa è letteralmente la tua **Ipotesi Induttiva**. La sostituisci (es. rimpiazzando l'intero blocco delle filter con `len(L)`), e l'equazione collassa banalmente in `1+len(L) = 1+len(L)`, chiudendo la dimostrazione per la proprietà riflessiva.

**In sintesi:**

1. **L'induzione su `L`** serve ad aprire la lista.
2. **L'espansione** ti svela il calcolo interno.
3. **I casi su `f(x)`** ti servono a superare l'ostacolo degli `if` apparsi.
4. **L'Ipotesi Induttiva** fa quadrare l'algebra finale per dimostrare l'uguaglianza (`=`).