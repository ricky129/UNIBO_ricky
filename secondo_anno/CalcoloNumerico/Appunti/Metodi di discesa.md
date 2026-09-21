[[UNIBO_ricky/secondo_anno/CalcoloNumerico/Appunti/Calcolo numerico|← Calcolo Numerico]]

Date: December 8, 2025
Created by: Riccardo Marchesini
Last updated time: February 6, 2026 11:18 AM

# Il problema

I **metodi di discesa** costituiscono la classe di algoritmi iterativi fondamentali per risolvere i problemi di [**ottimizzazione non vincolata**](Ottimizzazione%20non%20vincolata.md). Essi ci servono per trasformare le condizioni teoriche di ottimalità (gradiente nullo) in una procedura pratica e numericamente stabile che garantisca di raggiungere un minimo locale.

Nelle pagine precedenti abbiamo definito i metodi iterativi come una successione di vettori $x_0, x_1, x_2,...$ definiti dall’iterazione:

$$
x_{k+1} = x_k + a_kp_k
$$

dove il vettore $p_k$ è una **direzione di discesa** e lo scalare $a_k$ è un parametro positivo chiamato **lunghezza del passo** che indica la distanza di cui ci si deve muovere lungo la direzione $p_k$. Questi due parametri sono scelti in modo da garantire:

- la decrescita di $f(x)$: $p^t \nabla f(x) < 0$;
- la convergenza dell’algoritmo: $\lim_{k \to \infty} \nabla f(x_k) = 0$

Un **metodo con ricerca in linea** è un metodo iterativo che ha il seguente schema generale:
Dato $x_0$, per $k = 0, 1, 2,...$

1. determinare una direzione di discesa $p_k$ usando il metodo del gradiente o di Newton;
2. determinare una lunghezza del passo $\alpha_k$;
3. porre $x_{k+1} = x_k + a_k p_k$ . Incrementare $k$ (ad esempio, $k←k+1$) e tornare al punto 1.

# Scelta della direzione di discesa $p_k$

La fase 1 dello schema generale richiede la determinazione del vettore $p_k$, che deve soddisfare la condizione di discesa $p_k^T∇f(x_k)<0$. Esistono due classi principali di metodi:

### 1. Metodo del Gradiente, direzione di massima discesa

Il metodo più semplice e basilare consiste nello scegliere la direzione opposta al gradiente:

$$
p_k=−∇f(x_k)
$$

Questa direzione è garantita per essere una direzione di discesa (a meno che $∇f(x_k)=0$ e offre la massima riduzione della funzione per un passo infinitesimo. Tuttavia, è noto per avere una convergenza lenta e "a zig-zag" vicino al minimo.

### 2. Metodo di Newton per l'ottimizzazione

Il Metodo di Newton utilizza l'informazione di **curvatura** della funzione (la Matrice Hessiana, $H(x)=∇^2f(x)$) per definire una direzione più efficace. La direzione di Newton $p_k^N$ è definita come la soluzione del sistema lineare:

$$
H(x_k)p_k^N=−∇f(x_k)
$$

O, formalmente, se l'Hessiana è invertibile:

$$
p_k^N=−[H(x_k)]^{−1}∇f(x_k)
$$

Questa direzione è superiore perché, se la funzione fosse perfettamente quadratica, il metodo convergerebbe in un solo passo. Nelle funzioni generiche, offre una **convergenza quadratica** (molto rapida) in prossimità del minimo, ma è più costoso computazionalmente per via della necessità di calcolare e invertire la matrice Hessiana ad ogni iterazione.

<aside>
💡

Al fine di ottenere un metodo robusto ed efficiente è necessario modificare opportunamente il metodo di Newton puro. Esistono infatti varianti che però non esaminiamo in questo corso.

</aside>

# Criteri di arresto e fallimenti

Negli algoritmi di ottimizzazione esistono diversi criteri per far terminare le iterazioni e che possono indicare il raggiungimento di una soluzione oppure il fallimento dell’algoritmo. Negli algoritmi di ottimizzazione non vincolata per criterio di arresto si intende il criterio che dovrebbe indicare il raggiungimento con successo di un punto stazionario con la tolleranza specificata dall’utente.

$$
||\nabla f(x_k)|| \le \epsilon, \epsilon > 0
$$

# Scelta della lunghezza del passo

Esistono diverse tecniche, chiamate **tecnica di ricerca in linea** o di ricerca unidimensionale perché la ricerca di un nuovo iterato $x_{k+1}$ è fatta lungo la linea $y(\alpha) = x_k + \alpha p_k$.

Innanzitutto, la scelta di $\alpha _k|f(x_{k+1})<f(x_k)$ non è abbastanza per garantire la convergenza del metodo.

## Ricerca in linea inesatta

Il passo $\alpha_k$ viene determinato con riferimento alla funzione di una sola variabile reale $\phi: \real \to \real$ definita, per $k$ fissato, da:

$$
\phi (\alpha)=f(x_k + \alpha p_k)
$$

che caratterizza l’andamento di $f$ lungo la direzione di ricerca $p_k$.

A differenza della ricerca esatta, l'obiettivo qui **non è minimizzare** $ϕ(α)$, ma trovare un passo $a_k$ che garantisca una **decrescita sufficiente** (senza essere troppo piccolo), riducendo così il costo computazionale. Questo va fatto seguendo le condizioni di Wolfe, con $0 < c_1 < c_2 < 1$:

- **condizione di Armijo**, la quale assicura una **decrescita sufficiente di** $f$ ****nella direzione $p$ $\implies$convergenza:

$$
f (x_k + αp_k ) ≤ f (x_k ) + c_1α∇f (x_k )^T p_k
$$

- **condizione della curvatura**, la quale impedisce che $a_k$ divenga troppo piccolo $\implies$ tempo di computazione troppo lungo:

$$
∇f (x_k + α_k p_k )^T p_k ≥ c_2∇f (x_k )^T p_k 
$$

## Algoritmo di backtracking

Nell’algoritmo di backtracking, inizialmente si pone $\alpha = \bar{\alpha}$ ( di solito $\bar{\alpha} = 1$). Quindi si riduce questo valore finché non si sia trovato un valore $\alpha_k$ per cui sia soddisfatta la condizione di Armijo.

**Passaggi:**

1. Si esamina se l’attuale valore di $\alpha$ non soddisfa la condizione di Armijo;
2. se ciò avviene, si riduce $\alpha$ di un fattore $\rho < 1$, cioè si pone $\alpha = \rho \alpha$ e si esamina la condizione di Armijo con questo nuovo valore di $\alpha$;
3. Quando, finalmente, si trova un valore di $\alpha$ per cui la disuguaglianza di Armijo è soddisfatta, questo valore è il parametro $\alpha_k$ che si cercava;

<aside>
💡

Nella pratica spesso si sceglie $\rho = \frac{1}{2}$ e quindi $\alpha_k$ è il primo numero della successione $\{1, \frac{1}{2}, \frac{1}{4},...,\frac{1}{2^i},...\}$   che verifica la condizione di Armijo.

</aside>

### Pseudocodice

![image.png](Metodi%20di%20discesa/image.png)

## Ricerca in linea esatta

Consiste nel calcolare il valore $α_k$ che risolve esattamente il problema di minimizzazione unidimensionale, ovvero:

$$
\alpha_k=\arg \min_{\alpha > 0} f(x_k+\alpha\rho_k)
$$

a differenza di accontentarsi delle disequazioni dei metodi precedenti.

Per trovare tale minimo, si impone la condizione di stazionarietà $ϕ'(α_k)=0$. Applicando la regola della derivazione a catena, questa condizione si traduce nella proprietà fondamentale:

$$
∇f(x_{k+1})^Tp_k=0
$$

Questa equazione implica che:

- il gradiente $∇f(x_{k+1})$ nel nuovo punto $x_{k+1}$ è **ortogonale** alla direzione di ricerca appena percorsa $p_k$;
- **geometricamente**, ciò significa che si è raggiunto il "fondo della valle" lungo la retta definita da $p_k$: in quel punto la pendenza di $ϕ(α)$ è nulla e qualsiasi ulteriore movimento lungo $p_k$ farebbe aumentare il valore della funzione (la direzione $p_k$ diventa tangente alla curva di livello in
$x_{k+1}$);
- a livello pratico, la ricerca esatta massimizza la precisione del **singolo passo**, ma è computazionalmente costosa. Spesso si preferisce una **ricerca in linea inesatta** (che richiede solo una decrescita sufficiente e non il minimo esatto) poiché riduce il costo di calcolo per iterazione pur garantendo la convergenza globale dell'algoritmo.

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di codice
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/Ottimizzazione/metodoGradiente.py|metodoGradiente.py]] — Discesa del gradiente con backtracking
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/Ottimizzazione/metodoGradiente2.py|metodoGradiente2.py]] — Variante discesa del gradiente con test di arresto
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/metodogradientesing.py|codiceProf/metodogradientesing.py]] — Script docente: discesa del gradiente
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/ipynb/GD_web.ipynb|codiceProf/ipynb/GD_web.ipynb]] — Notebook docente sul gradiente di discesa
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Appunti/Metodi di discesa/GD_web.ipynb|GD_web.ipynb]] — Quaderno Jupyter sul metodo del gradiente
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/2/2.py|Homeworks/2/2.py]] — Script homework 2: ottimizzazione non vincolata e discesa del gradiente
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/2/Ottimizzazione.ipynb|Homeworks/2/Ottimizzazione.ipynb]] — Notebook Jupyter homework 2: metodi di discesa e ottimizzazione