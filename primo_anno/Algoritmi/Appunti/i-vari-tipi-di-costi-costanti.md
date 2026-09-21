[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# I vari tipi di costi costanti

La forma che assume la componente non ricorsiva dopo $i$ iterazioni nello sviluppo di un’equazione di ricorrenza $T(n) = aT(n/b) + f(n)$ dipende da due fattori:

1. **Il numero di chiamate ricorsive ($a$)**: ovvero quante volte la funzione richiama se stessa.
2. **Il costo delle operazioni non ricorsive $f(n)$**: ovvero se il costo fuori dalla ricorsione è una costante fissa $c$, oppure se dipende da $n$ (es. $n$, $n^2$).

Si distinguono tre casi principali:

### 1. Quando diventa $c \cdot i$ (Costo accumulato lineare)

Questo accade quando l’equazione effettua **una singola chiamata ricorsiva ($a=1$)** e il costo esterno è una **costante fissa ($c$)**.

**Esempio:** $T(n) = T(n/2) + c$.
Sviluppando iterativamente:
* Passo 1: $T(n) = T(n/2) + c$
* Passo 2: $T(n) = [T(n/4) + c] + c = T(n/4) + 2c$
* Passo 3: $T(n) = [T(n/8) + c] + 2c = T(n/8) + 3c$

Poiché il coefficiente della chiamata ricorsiva è 1, il costo costante non viene moltiplicato ad ogni livello. Ad ogni iterazione si aggiunge semplicemente un nuovo $+c$. Dopo $i$ iterazioni, avrai sommato la costante $c$ per $i$ volte, ottenendo proprio **$c \cdot i$**.

### 2. Quando diventa una sommatoria (es. $\sum_{k=0}^{i-1} 2^k c$)

Questo avviene quando c’è **più di una chiamata ricorsiva ($a > 1$)** e il costo esterno è una costante $c$.

**Esempio:** $T(n) = 2T(n/4) + c$.
Come abbiamo analizzato prima, quel $2$ davanti a $T$ moltiplica tutto ciò che esce dallo sviluppo di $T$:
* Passo 1: $T(n) = 2T(n/4) + c$
* Passo 2: $T(n) = 2[2T(n/16) + c] + c = 2^2 T(n/16) + 2c + c$
* Passo 3: $T(n) = 2^2[2T(n/64) + c] + 2c + c = 2^3 T(n/64) + 2^2c + 2c + c$

Qui i $+c$ non si sommano semplicemente come nel caso precedente, ma ogni nuovo $c$ viene moltiplicato per le potenze crescenti del numero di chiamate ricorsive (in questo caso $2$). Per raggruppare questa sequenza di somme ($2^2c + 2c + c$) usiamo obbligatoriamente la sommatoria **$\sum_{k=0}^{i-1} 2^k c$**.
*(Nota: Se l’equazione fosse stata $4T(n/4) + c$, la sommatoria sarebbe stata $\sum_{k=0}^{i-1} 4^k c$).*

### 3. E quando diventa $2^i \cdot c$? (Il costo del caso base)

Il termine moltiplicato per $a^i$ rappresenta il costo totale delle chiamate al caso base.

Se guardi la struttura finale dopo $i$ iterazioni dell’esempio precedente:
$T(n) = \mathbf{2^i T(n/4^i)} + \sum_{k=0}^{i-1} 2^k c$

Quando la ricorsione si ferma (cioè quando l’input $n/4^i$ scende a $1$), la funzione $T(1)$ ha un suo costo costante, chiamiamolo $d$ (o $c$). Sostituendolo, la prima parte dell’equazione diventa proprio **$2^i \cdot d$**.
Cosa significa concettualmente? Il valore $2^i$ rappresenta il **numero totale di foglie** dell’albero di ricorsione, e tu lo stai moltiplicando per il costo fisso sostenuto da ciascuna di quelle foglie.

### Caso extra: e se il costo esterno fosse una variabile come $n$?

Se $f(n)$ non è una costante $c$ ma dipende dall’input (es. $n$), la situazione si evolve ancora in modo diverso, perché l’input si restringe ad ogni chiamata.
Ad esempio, in $T(n) = T(n/2) + \mathbf{n}$:
* Passo 1: $T(n/2) + \mathbf{n}$
* Passo 2: $T(n/4) + \mathbf{n/2} + \mathbf{n}$
* Passo 3: $T(n/8) + \mathbf{n/4} + \mathbf{n/2} + \mathbf{n}$

Qui il costo cambia ad ogni passo, generando una serie geometrica diversa: estraendo la $n$ otterresti $n \sum_{k=0}^{i-1} (1/2)^k$.

**In sintesi:**
* Se davanti a $T$ non c’è nulla ($a=1$) e il costo è costante $\rightarrow$ **diventa $c \cdot i$**.
* Se davanti a $T$ c’è un numero ($a>1$) e il costo è costante $\rightarrow$ **diventa una sommatoria $\sum a^k c$**.