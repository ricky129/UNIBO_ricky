[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Il Master Theorem tra Foglie e Nodi

Nell’applicazione del Master Theorem all’equazione di ricorrenza $T(n) = aT(n/b) + f(n)$, il termine fondamentale di paragone è $n^{\log_b a}$, che rappresenta il numero totale di foglie dell’albero di ricorsione (il costo per l’esecuzione dei casi base). La funzione $f(n)$ rappresenta invece il costo delle operazioni non ricorsive svolte in ciascun nodo interno (partizionamento e ricombinazione).

Il Master Theorem valuta quale di queste due componenti domini asintoticamente la complessità complessiva:

- **Caso 1**: Se il lavoro nei nodi interni $f(n)$ cresce polinomialmente più lentamente rispetto al numero di foglie $n^{\log_b a}$, ovvero $f(n) = O(n^{\log_b a - \epsilon})$ per una costante $\epsilon > 0$, la complessità totale è dominata dal costo delle foglie: $T(n) = \Theta(n^{\log_b a})$.

### Esempio applicativo

Si consideri la ricorrenza $T(n) = 2T(n/2) + \log n$:
1. Si calcola il numero di foglie: $n^{\log_2 2} = n^1 = n$.
2. Il costo del lavoro interno è $f(n) = \log n$.
3. Per dimostrare che $f(n)$ cresce polinomialmente più lentamente di $n$, si applica il fattore $\epsilon > 0$. Scegliendo ad esempio $\epsilon = 0.5$, si verifica se $\log n = O(n^{1 - 0.5}) = O(n^{1/2})$.
4. Poiché la funzione logaritmica $\log n$ cresce asintoticamente più lentamente rispetto alla radice quadrata $n^{1/2}$, il requisito del Caso 1 è soddisfatto.

Di conseguenza, il costo totale è dominato dalle foglie: $T(n) = \Theta(n)$.