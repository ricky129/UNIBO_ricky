# Catena di Markov

$\{X_n\} \text{ di v.a. i.i.d.} \implies LGN$.

una $\{X_n\} \text{ di v.a. i.i.d.}$ è un caso particolare di processo stocastico.

Processo stocastico: associa $t$ a $X_t$, con $X_t$ v.a. Non associo più al tempo t un numero secco $f(t)$, ma visto che sto studiando un fenomeno che evolve in maniera aleatoria nel tempo, allora $X_t$ è una v.a. $X_t$: $\omega \to X_t(\omega)$. Per ogni esito di $X_t(\omega)$ ho un esito differente del mio caso di studio, una “traiettoria” del processo stocastico.

## 1° oss. (richiamo)

In una catena di Markov c’è qualche tipo di indipendenza.

$A$ e $B$ eventi, $P(B)>0$.
$P(A|B)=\frac{P(A \cap B)}{P(B)}$.

Prob di A condizionata a B.

$(\Omega, P)$, fisso B evento t.c. $P(B)>0, P(\cdot B)$ è una ? di prob. di $\Omega$.

Aggiorno la probabilità degli eventi sulla base dell’informazione che l’evento B è avvenuto.

## 2° oss.

Consideriamo $\{X_n\}$ di v.a. su $(\Omega, P)$. Ci occuperemo di variabili discrete, ossia t.c. assumano un numero finito di valori $\in \mathbb{N} = S$.

### DEF

$\{X_n\}$ è una catena di Markov se:

- $P(x_{n+1})=j | X_1 = i_1, X_2 = i_2, …, X_n = i)=P(X_{n+1}=j|X_n=i). \forall i, j.\in S$

Qual è la probabilità che $X_n+1$ assuma un valore j sapendo tutto quello che è successo fino all'istante n? Ovvero, la catena di Markov dice che P(futuro|presente e passato) = P(futuro|presente). Condizionare al presente e al passato è la stessa cosa di avere l’informazione al presente, anche questa è una probabilità di perdita di memoria.

## 3° oss.

Se $X_n$ è i.i.d $\implies P(x_{n+1}) = P(X_{n+1}=j|X_n=i) = P(X_{n+1}=j)$.

Questo che lo fa funzionare è che ci sia una concatenazione di dipendenza, ma che va solo dallo stato n allo stato $n+1$, non da tutto quello che viene prima. Lo stato i.i.d è chiaramente una catena di Markov, ma ci sono altri casi meno ovvi, in cui c’è una dipendenza che dice che “per stimare meglio $n+1$, conoscendo tutta la traiettoria di quello che è successo prima, è la stessa cosa di stimare quello che è successo al tempo precedente”.

NoBo Se $A$ e $B$ sono indip $\implies P(A|B)=\frac{P(A \cap B)}{P(B)} = P(A)$.

Se $X_n$ è una catena di Markov $\implies P(X_{n+1}=j|X_n=i)=\pi_{i,j}(n). \forall i,j. \in S. \forall n \in \mathbb{N}$.

$X_n$ è omogenea se $\pi_i,j$ non dipende da n. consideriamo solo il caso omogeneo.

$\pi=(\pi_i,j), 1≤i,j≤n$. = matrice di transizione.

$\pi_i,j =$ la prob che $X_{n+1} = j$ condiz. a $X_n = i$.

Ovviamente $\forall i,j. 0≤pi_i,j≤1$. 1)

Inoltre, $\sum_{j=1}^{n} \pi_i,j = 1$. 2) Ovvero, la somma delle componenti di ogni riga = 1. , ovvero $\sum_{j=1}^{n} P(X_{n+1} | X_n = i)$ e il fatto $P(\cdot|X_n = i)$ è una ? di prob. Una matrice che soddisfa 1 e 2 si chiama matrice stocastica.

Es. Meteo

$S$ = sole, $R$ = rain

$X_n$ sarebbe la situazione al giorno Nesimo, ovvero o S o R.

Supponiamo che $X_n$ sia una catena di Markov con $P(X_{n+1} = S | X_n = S) = 0.9$.

Ovvero sapere che ci sia bel tempo sapendo che il giorno prima ci sia stato bel tempo. Invece $P(X_{n+1} = S | X_n = R) = 0.4$. Il fatto che una settimana prima ci sia il sole, o un anno prima, non influenza il meteo attuale: ci interessa solo il giorno prima, perché se un giorno c’è il sole è più prob che il giorno dopo ci sia il sole.

$\pi_ =$

| 0.9 | 0.1 |
| --- | --- |
| 0.4 | 0.6 |

Anche con meno dati dell’intera matrice posso completarla con il fatto che la somma per righe sia 1.

## Oss

Se ${X_n}$ è una catena di Markov.

traiettoria/cammino = $(X_1 = i_1)\cap (X_2=i_2) \cap ... \cap (X_n=i_n), \text{per }i_1, ..., i_n \in S$ si rappresenta $i_1 \to i_2 \to i_3 \to … \to i_n$.

Rappresentazione di una catena di Markov come un grafo orientato (esempio del meteo):

$\pi_{i,j} = P(i \to j)$, ovvero 0.4 è la prob da R a S (o il contrario)?

0.9 è da S a S.

Un esempio di traiettoria: $S\to S\to R\to S\to R\to R\to...$ Si può scrivere sopra alle frecce la probabilità, e.g., 0.9, 0.1, 0.4.

## Oss

(le virgole sono intersezione)

$P(X_1 = i_1, X_2 = i_2,…, X_n = i_n) =$ formula di moltiplicazione.

Quando devo calcolare la prob di una intersezione di eventi, la formula di molt mi dice che è uguale a:
$P(X_1 = i_1)P(X_2 = i_2|X_1 = i_1)P(X_3=i_3|X_1 = i_1, X_2=i_2)… P(X_n = i_n | X_1 = i_1, X_2 = i_2, …, X_{n-1} = i_{n-1})$. Parto dal voler calcolare la prob di una certa traiettoria, la scrivo come un prodotto di prob condizionate, e se ho una catena di Markov, le prob condizionate che contengono dei termini del passato diventano inutili per lo stato attuale e utili solo per gli stati precedenti:
$P(X_1=i_1)P)(X_2=i_2|X_1=i_1)P(X_3=i_3|X_2=i_2)…P(X_n=i_n|X_{n-1}=i_{n-1})=P(X_1=i_1)\pi_{i_1,i_2} \pi_{i_2,i_3},…, \pi_{i_{n-1},i_n}$

Quindi ? diventa semplicemente il prodotto delle probabilità di transizione.

| 0 | $\pi_{1,2}$ | $\pi_{1,3}$ | 0 |
| --- | --- | --- | --- |
| 0 | 0 | 0 | $\pi_{2,4}$ |
| 0 | $\pi_{3,2}$ | 0 | $\pi_{3,4}$ |
| $\pi_{1,4}$ | 0 | 0 | 0 |

grafico degli stati sulle slides

traiettoria $1\to 3\to 2\to 4$

$P(1\to 3\to 2\to 4)=P(X_1=1)\pi_{1,3} \pi_{3,2} \pi_{2,4} = \pi_{1,3} \pi_{3,2} \pi_{2,4}$.

## Oss

La densità discreta di $X_{n+1}$

$P_{X_{n+1}} = P(X_{n+1}=j)$ è un vettore di $\R^n$

$\tau_{i,j}=P(X_{n+1}=j|X_n=i)$ è una matrice di $\N \times \N$ in cui la riga i-esima è $P_{X_{n+1
}}( | X_n=i)$

## Prop

Se $X_n$ è una catena di Markov con matrice di transizione $\pi \implies$

$$
P_{X_n}=P_{x_1}\pi^n
$$

$\forall n≥1, P_{X_n} \text{(vettore di }\R^n)$.

$\pi^m$ prodotto m volte della matrice $\pi$

ossia la legge (densità discreta) di $X_{n+1}$ me la posso ricavare a partire dalla legge iniziale, è il prodotto (matrice per vettore) per la potenza n-esima della matrice di transizione. 

$\pi_{1,2}^4$ ovvero andare dalla posizione 1 alla posizione 2 in esattamente 4 passaggi. Posso circolare dentro lo stesso stato per quante volte voglio.

---

### Esempio

$S=\{1,2,3,4,5\}$

$\pi=$

| 1/2 | 1/2 | 0 | 0 | 0 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | 0 |
| 1/3 | 0 | 0 | 1/3 | 1/3 |
| 0 | 0 | 0 | 0 | 1 |
| 0 | 0 | 0 | 1/2 | 1/2 |

1,2,3 è una **classe comunicante**: tutti gli stati sono comunicanti. Anche 4,5. 1,2,3 è una **classe aperta**, ovvero ci posso uscire. La catena non è irriducibile (**riducibile** = tutti gli stati sono comunicanti).

## Oss

$LGN$ per $X_n$ i.i.d. (indipendenti e identicamente distribuite) ?

Se $X_n$ è una catena di Markov:

- in generale le $x_n$ non sono indipendenti;
- le $x_n$ non sono in generale i.d.

Poiché $P_{x_{n+1}}=P_{x_n}\cdot \pi$

### DEF **Distribuzione misura di prob. invariante**

$\bar{p}$ è una distribuzione su $S=\{1,\_,n\}$

$\bar{p}_i = P(\{i\}), \bar{p}=(\bar{p}_1,\_,\bar{p}_n)\in \R^n$

$\bar{p}$ è invariante per la matrice di transiz. $\pi$ se vale $\bar{p}=\bar{p}\cdot \pi$, ovvero p è un punto fisso.

## 1° oss

Sia $X_n$ una catena di Markov con matrice di transiz. $\pi$.

Se $P_{X_1}$ è invariante per la matrice di $\pi \implies$

$$
P_{X_{n+1}}=P_{X_n}\cdot \pi = ...=P{X_1}\cdot \pi ^n=P_{X_1}
$$

Se ho una catena di Markov e parto da una distr. invariante, ottengo che le mie variabili $x_n$ sono identicamente distribuite, quindi hanno tutte la stessa legge, ovvero ritrovo la situazione della $LGN$.

## 2° oss

Supponiamo esista lim n infinito $P_{X_{n+1}}=\bar{p}$, vettore di $\R^n$ in una successione di $\R^n$. Che è uguale al limite per n a infinito di $P_{X_1} \pi ^n$, come abbiamo detto sopra.

$\implies \bar{p}$ è invariante per $\pi$. Ovvero, se il limite esiste dev’essere una distribuzione invariante.

Infatti:

$$
P_{X_{n+1}}=P_{X_n}\cdot \pi
$$

per $n \to \infin$ diventa:

$$
\bar{p}=\bar{p}\pi
$$

Quindi una distribuzione invariante è uno dei possibili limiti di $P_{X_n}$ (se esiste). Questo liimite dev’essere cercato in modo che soddisfi l’equazione soprastante, ovvero:

$\pi$ è un autovettore di $\pi$ con autovalore 1 (matrice $\N \times \N: \pi v = \lambda v$).

Quindi lo devo cercare tra gli autovettori della matrice di transizione $\pi$.

## Esempio

$S=\{1,2\}, \pi =$

| 0 | 1 |
| --- | --- |
| 1 | 0 |

$$
P_{X_1}=\delta_1 \text{ ossia }X_1=1
$$

$$
P_{X_1}=(1 \space 0)
$$

$$
P_{X_2}=P_{X_1}\cdot \pi = (1 \space 0)
$$

| 0 | 1 |  |
| --- | --- | --- |
| 1 | 0 |  |
|  |  |  |

$=(0 \space 1)$

$X_3=?$