[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Indici delle Sommatorie nel Metodo Iterativo e Ricorrenze

Per stabilire se una sommatoria debba partire da $0$ o da $1$ nell’analisi delle equazioni di ricorrenza con il metodo iterativo, occorre verificare il primo termine della sequenza dei costi non ricorsivi accumulati.

Dato lo sviluppo di una ricorrenza

$T(n) = aT(n/b) + f(n)$

, la sequenza dei costi non ricorsivi è:

$$
f(n) + a \cdot f(n/b) + a^2 \cdot f(n/b^2) + \dots
$$

Il primo termine della somma è sempre la funzione originale

$f(n)$

.

### 1. Quando usare $k=0$ (Il caso più comune)

Si utilizza $k=0$ quando la formula generale contiene un termine elevato alla $k$ (o moltiplicato per $k$) ed è necessario che tale termine valga $1$ al primo passaggio per riottenere esattamente $f(n)$.
- **Esempio 1:** In $T(n) = 2T(n/4) + c$, il primo termine è la costante $c$. Se si modella il costo generale come $2^k c$, per ottenere $c$ al primo passaggio si deve impostare $k=0$ (poiché $2^0 c = c$). Se si partisse da $k=1$, il primo termine verrebbe moltiplicato per la base, perdendo il costo della prima chiamata.
- **Esempio 2:** In $T(n) = T(n/2) + n$, la sequenza è $n + n/2 + n/4 + \dots$, modellata come $n \sum_{k=0}^{i-1} (1/2)^k$. Partendo da $k=0$, il primo termine è $n \cdot (1/2)^0 = n$.

L’uso dell’indice di partenza $k=1$ nel metodo iterativo richiederebbe di riscalare la formula all’interno della sommatoria (es. $\sum_{k=1}^{i} 2^{k-1} c$). Risulta quindi più conveniente far partire l’indice da $k=0$ (es. $\sum_{k=0}^{i-1} 2^k c$).

### 2. Quando usare $k=1$ (Nei cicli `for`)

La sommatoria parte da 1 quando si traduce direttamente un ciclo `for` definito nello pseudocodice dell’algoritmo (es. `for i = 1 to n-1` si traduce in $\sum_{i=1}^{n-1}$).

### Verifica della sommatoria

Dopo aver definito la sommatoria, si esegue una verifica sostituendo all’indice di partenza il suo valore iniziale (0 o 1). Se il risultato ottenuto corrisponde esattamente al termine noto $f(n)$ dell’equazione di partenza, l’indice è corretto; in caso contrario, occorre regolare l’indice o correggere la formula interna.