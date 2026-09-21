[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

**Obiettivo**

- Generalizzare indicizzazione in un array ordinario

Le Tabelle Hash hanno un costo medio $O(1)$.

# **Tabelle Hash**

Allochiamo array di dimensione $m$, dove $m = \Theta(K)$, utilizziamo una funzione hash che mappa tutte le chiavi $h : U \to [0, ..., m-1]$

- $m$ = dimensione tabella;
- $T$ = tabella (array).
- **Indirizzamento Hash**:
    - $h(k)$ è il valore hash della chiave $k$;
    - $h$ trasforma una chiave $k$ in un indice dell’array $T$;
    - **Problema**: hash è una funzione suriettiva: prende valori da un dominio immenso $U$ per mapparlo su un codominio molto piccolo $m$. Per questo motivo, **è impossibile evitare le collisioni**.
- **Funzione Hash**:
    - Calcolata velocemente;
    - Garantisce una buona distribuzione delle chiavi su $T$ (**hashing uniforme semplice**);
    - Buona distribuzione minimizza il rischio di collisioni;
    - Gestione delle collisioni;
    - Allocazione di un array di dimensione sufficientemente grande,
    - La scelta migliore per la dimensione $m$ dipende dalla funzione hash e dal metodo utilizzato per gestire le collisioni.
    - Poiché non sappiamo quasi mai a priori quante chiavi andremo a memorizzare, per capire se l'array è "sufficientemente grande" si usa il **fattore di carico** $α=n/m$. Se le prestazioni peggiorano perché la tabella si riempie troppo (es. $α$ **supera lo 0.75), la tabella va ridimensionata e ricostruita.

# Funzioni Hash

Una funzione hash deve essere in grado di  distribuire uniformemente le chiavi in base agli indici, i quali, quindi, devono essere equiprobabili. Una funzione hash può essere calcolata in tempo costante $O(1)$, ma ci accontentiamo di funzioni hash sufficientemente veloci. I valori chiave sono tutti valori interi non negativi.

## Metodo della Divisione

Implementazione più semplice

$k(k) = k$ mod $m$ 

- se $m = 12, k = 100 \to h(k) = 4$;
- se $m = 10, k = 101 \to h(k) = 1$.

Troppo semplice trovare una chiave che va in collisione.

## Metodo della Moltiplicazione

$$
h(k) = [m(kC - [kC])]
$$

- $m$ = numero slot arr;
- $C$ costante 0 < $C$ < 1.

Svantaggi:

- Costante $C$ influenza l’uniformità di $h$;
- $C = (\sqrt5 - 1)/2$.

## Metodo della codifica algebrica

$h(k) = (k_nx^n + k_{n-1}x^{n-1}+...+k_1x + k_0) \mod m$

Svantaggi:

- $n$ addizioni e $n * (n+1)/2$ prodotti $(n = \Theta(\log k))$.

Regola di Horner: abbassare il costo da quadratico a lineare sul numero di cifre sulla chiave k del calcolo della funzione hash basata sul metodo della codifica algebrica. Dato che il numero di cifre di una chiave è tipicamente un numero relativamente piccolo, possiamo assumere un costo
costante per il metodo della codifica.

- Costo = $\Theta(\log k)$.

# Risoluzione delle collisioni

## Concatenamento (Lista di trabocco)

- Le chiavi k con lo **stesso valore hash** h(k) = i sono memorizzate
in una lista concatenata (lista di trabocco).
- Lo slot T[i] contiene il puntatore alla testa della lista contenente
tutte le chiavi k con hash h(k) = i

![image.png](Tabella%20Hash/image.png)

### Implementazione tramite liste di trabocco

```java
function search(HashTab T , Key k) → Data
	tmp = llsearch(T [h(k)], k)
	if tmp̸ = NIL then return tmp.data
	else return NIL

function insert(HashTab T , Key k, Data d)
	tmp = llsearch(T [h(k)], k)
	if tmp̸ = NIL then tmp.data = d
	else llinsert(T [h(k)], k, d)

function delete(HashTab T , Key k)
	lldelete(T [h(k)], k)
```

### Analisi del costo

Dimensione della tabella.
Non impone vincoli sulla dimensione del vettore $T[0, · · · , m − 1]$
Vincoli eventualmente imposti dalla funzione hash
Se m troppo grande, rischio di sprecare spazio
Se m troppo piccolo, liste di collisione lunghe ⇒ nel caso pessimo operazione di ricerca di una chiave ha un costo lineare sulla dimensione della lista.

### Costo delle operazioni dizionario

Sia L la lunghezza della lista di collisione più lunga

- **SEARCH**: costo nel caso pessimo $O(L)$, caso ottimo $O(1)$
- **INSERT**: costo nel caso pessimo $O(L)$, caso ottimo $O(1)$
- **DELETE**: costo nel caso pessimo $O(L)$, caso ottimo $O(1)$
N.B. L = O(n), dove n = numero di elementi nella tabella
N.B. Il costo pessimo non dipende da m ma dal numero di elementi n
Riusciamo a analizzare il caso medio?

## Analisi del costo medio

Nelle tabelle hash c’è un parametro **load factor** che è il rapporto tra il numero degli elementi memorizzati n e la dimensione della tabella m:

$$
\alpha = \frac{n}{m}
$$

### Ricerca con insuccesso

Sotto l’assunzione di hashing uniforme semplice, una ricerca senza successo in una tabella hash con concatenamento ha costo $\Theta(1+\alpha)$: quindi il costo medio dipende dal fattore di bilanciamento.

- Dim:
    - Assunto hashing uniforme semplice, e data k non presente nella tabella, gli m slot di T sono tutti egualmente probabili per la codifica hash h(k).
    - Se k non compare nella tab, la ricerca visita tutte le chiavi della lista che ha in media $\alpha$ chiavi.
    - Costo medio: tempo di hashing h(k) (costo medio 1) + tempo
    di visita della lista T [h(k)] (costo medio α) ⇒ Θ(1 + α)

### Ricerca con successo

Sotto assunzione di h u. s., una ricerca con successo in una tab hash con concatenamento ha costo medio $\Theta(1+\alpha)$

- Dim
    - Sotto l’assunzione di hashing uniforme semplice, data una chiave k non presente nella tabella, gli m slot di T sono tutti ugualmente probabili per la codifica hash h(k).
    - Se k compare nella tabella (ricerca con successo), la ricerca
    visita in media all’incirca metà delle chiavi nella lista $T [h(k)]$, che ha in media α chiavi
    - **Costo medio**: tempo di hashing $h(k)$ (costo medio 1) + tempo
    medio di visita della lista $T[h(k)]$ (costo medio α/2) ⇒
    $Θ(1 + α/2) = Θ(1 + α)$
    
    Si assume che mediamente il numero massimo di nodi (n) per ciascuna cella della Tabella si $O(m)$.
    
    Quindi dato che il costo medio delle operazioni dizionario è $\Theta(1+\alpha)$ , con questa assunzione ci ritroviamo con costo $O(1)$.
    

## Indirizzamento Aperto

- Tutte le chiavi memorizzate nella stessa tabella
- Ogni slot contiene chiave o NIL
- Slot occupato, ne cerco uno alternativo tramite il prossimo **passo di ispezione**.

La funzione hash prende in input anche un intero corrispondente al passo di ispezione

```java
function search(HashTab T , Key k) → Data
	i = 0
	repeat
		j = h(k, i) ▷ hash value at step i
		if T [j].key == k then
			return T [j].data
		i = i + 1
	until T [j] == NIL or i == T .size
	return NIL
--------------------------------------------
function insert(HashTab T , Key k, Data d)
	i = 0
	repeat
		j = h(k, i) ▷ hash value at step i
		if T [j] == NIL or T [j] == DELETED then
			T [j].key = k
			T [j].data = d
			return
		i = i + 1
	until i == T .size
	error ”overflow ”
---------------------------------------------
function delete(HashTab T , Key k)
	i = 0
	repeat
		j = h(k, i) ▷ hash value at step i
		if T [j].key == k then
			T [j] = DELETED
		return i = i + 1
	until T [j] == NIL or i == T .size
```

### Costo computazionale

Nel caso pessimo queste funzioni dizionario base costano $O(m)$ con m che é la dimensione totale della tabella.

Come abbiamo visto prima con l’implementazione con liste di collisione, ci interessa l’analisi del costo medio. Esso è influenzato dalla strategia di ispezione.

# Strategie di ispezione

## Ispezione Lineare

$$
h(k, i) = (h'(k) + i) \text{ mod }m
$$

$h'(k)$ è una funzione hash ausiliaria

La funzione hash al primo passo è determinate per tutti i passi successivi. Se si ha una collisione, si ispeziona l’indice successivo

- Ogni slot è ispezionato una volta sola
- Possibili solo m sequenze distinte di ispezione

### Problema: clustering primario

Grandi gruppi di sotto sequenze occupate che diventano sempre più lunghe.

Uno slot vuoto preceduto da *p* slot pieni, viene riempito con probabilità $(p+1)/m$ che cresce proporzionalmente al crescere del numero di slot occupati.

Quindi i tempi medi di ricerca, nonché di inserimento e rimozione crescono,

## Ispezione quadratica

$$
h(k, i) = (h'(k) + c_1i + c_2i^2) \text{ mod }m
$$

Con $c_1$ e $c_2$ costanti non uguali e $h’(k)$ funzione di hashing ausiliaria.

- Quando si incontra una collisione si usa un passo quadratico
- Il primo indice $h’(k)$ determina l’intera sequenza
- Le ispezioni successive hanno un offset che dipende da una funzione quadratica corrispondente al passo di ispezione i.
- Possibilità di solo *m* sequenze distinte di ispezione.
- $c_1 \text{ e } c_2$ devono garantire un una permutazione di [0…m-1]

### Problema: clustering secondario

Due chiavi con lo stesso passo iniziale avranno la stessa sequenza di ispezione.

### Problemi dell’ispezione quadratica

- Clustering Secondario: Se due chiavi hanno la stessa ispezione iniziale, allora le loro sequenze di ispezione sono identiche
- c1 e c2 devono grantire una permutazione che rientri in tutti gli indici [0, …., m-1] della hash table

## Doppio hashing

$$
h(k, i) = (h_1(k) + ih_2(k)) \text{ mod }m
$$

Quando si ha una collisione si utilizza la funzione di hashing secondaria e l’indice di ispezione per determinare il prossimo slot da ispezionare.

- Evita clustering primario e secondario
- Per una coppia di chiavi diverse è più facile che gli hash di ciascuna chiave prodotto con la prima funzione e con la seconda siano diversi tra loro.
- Sono possibili più di m sequenze di ispezione

### Vincoli

La seconda funzione hash deve permettere di iterare su tutta la tabella e non deve mai restituire 0.

# Analisi del caso medio (Indirizzamento Aperto)

- Ricerca senza successo: assunzione di hashing uniforme semplice  e sequenze di ispezione equiprobabili. Il numero medio di ispezioni di una ricerca senza successo in una tabella hash con indirizzamento aperto e fattore di carico $\alpha < 1$ è al massimo $1/(1-\alpha)$
- Ricerca con successo: “””, numero medio di ispezioni “” al max $\frac{1}{\alpha} \ln \frac{1}{1-\alpha}$