[[UNIBO_ricky/secondo_anno/CalcoloNumerico/Appunti/Calcolo numerico|← Calcolo Numerico]]

Date: December 8, 2025
Created by: Riccardo Marchesini
Last updated time: February 6, 2026 10:13 AM

# Il problema

Non vogliamo più trovare lo zero di una funzione ma il suo minimo:

$$
x^* = \min_{x \in \real ^n} f(x)
$$

![image.png](Ottimizzazione%20non%20vincolata/image.png)

<aside>
💡

Il problema di ottimizzazione non vincolata viene risolto cercando i punti **stazionari** $x^∗∈ \real ^n$ che soddisfano le condizioni necessarie di ottimalità, incentrate sull'annullamento del gradiente $∇f(x)=0$.

Questo approccio teorico equivale a cercare lo zero del **vettore gradiente** $∇f(x)$ della funzione obiettivo $f(x)$ (che, attraverso le sue derivate parziali, genera il vettore gradiente $∇f(x)$), distinguendosi dai metodi iterativi classici (come [bisezione](Metodo%20di%20bisezione.md) o [punto fisso](Metodo%20del%20punto%20fisso.md)) che sono genericamente formulati per trovare lo zero di **una funzione** $g(x)$ **qualsiasi**, sebbene equivalente alla funzione di partenza $f(x)$, (ossia, risolvere $g(x)=0$) e non specificamente della derivata prima/gradiente.

In questo schema, il [**metodo di Newton**](Metodo%20di%20Newton.md) ha una doppia valenza: nella sua forma **classica** è un metodo per la ricerca di radici di una funzione $g(x)$ qualsiasi; ma viene **adattato** per l'ottimizzazione come un potente **metodo di discesa** applicato al gradiente $g(x)=∇f(x)$.

Poiché le condizioni di ottimalità non offrono una procedura costruttiva, la **strategia iterativa per l'ottimizzazione**, ovvero i [metodi di discesa](Metodi%20di%20discesa.md), implementa la ricerca di $x^∗$ attraverso un processo algoritmico che garantisce il movimento progressivo da $x_k$ a $x_{k+1}$ con una discesa garantita del valore di $f(x)$.

Detto in parole più semplici:
I metodi iterativi classici, ovvero bisezione e punto fisso, si pongono l’obiettivo di trovare lo zero di una funzione data, senza particolari condizioni. I problemi di ottimizzazione (sia vincolata che non), si pongono come obiettivo di trovare un minimo globale di una funzione data (che è diverso dal suo zero o radice), e lo fanno implementando i metodi di discesa. Nei problemi **non vincolati** l'unica cosa che conta è la pendenza $∇f$. Nei problemi **vincolati**, è necessario tenere conto anche del **confine** imposto dai vincoli.

</aside>

---

# Condizioni di ottimalità

Condizione per cui un punto $x^*$ risulti una **soluzione ottima, locale o globale** del problema.

## Condizione necessaria del primo ordine

$$
\text{Se } x^* \text{ è un minimo locale e } f \in C^1(I(x^*)) \implies \nabla f(x^*) = 0.
$$

<aside>
💡

$C^1(I(x^∗))$ Significa che $f$ è **differenziabile con continuità** (cioè, le sue derivate parziali esistono e sono continue) in un intorno $I(x^∗)$ di $x^∗$.

</aside>

- Un punto $x^*$ per cui $\nabla f(x^*) = 0$ è detto **punto stazionario**.
- $x^*$ punto di **minimo locale** $\implies x^*$ è un **punto stazionario**.

### Limitazione

Questa condizione non è abbastanza stretta per essere sicuri del contrario: Un punto in cui il gradiente è zero può essere:

- Un **minimo locale**;
- Un **massimo locale**;
- Un **punto di sella**.

Le **condizioni necessarie del secondo ordine** servono proprio a **classificare** la natura del punto critico, fornendo un test definitivo per stabilire se si tratta effettivamente di un minimo locale.

## **Condizioni necessarie del secondo ordine**

$$
\text{Se } x^* \text{ è un minimo locale e } f \in C^2(I(x^*)) \implies \\ \nabla f(x^*) = 0 \land \nabla ^2 f(x^*) \text { è semidefinita positiva}
$$

## Condizioni sufficienti (non necessarie) del secondo ordine

Sia:

- $f \in C^2(I(x^*))$;
- $\nabla f(x^*) = 0$;

$\implies$

![image.png](Ottimizzazione%20non%20vincolata/image%201.png)

- $x^*$ punto di **minimo locale stretto**$\impliedby x^*$ è un **punto stazionario** e $\nabla ^2 f(x^*)$ è semidefinita positiva.
- Possono esistere punti che soddisfano le condizioni necessarie del primo e del scondo ordine ma che non sono punti di minimo locale.

---

## 🏃 Strategia Iterativa per l'Ottimizzazione

Mentre le condizioni di ottimalità definiscono le proprietà che deve possedere un punto $x^∗$ (come avere gradiente nullo), gli algoritmi numerici per trovare tale punto operano in modo **iterativo**.

La transizione da $x_k$ a $x_k+1$ è definita dalla seguente formula:

$x_k+1=x_k+t_k⋅p_k$

In questa formula, gli elementi chiave sono:

- $p_k$ **direzione:** rappresenta il **vettore di spostamento** che indica la rotta da seguire. Affinché l'algoritmo sia efficiente, si sceglie una direzione pk che sia di **discesa**, ovvero che assicuri una diminuzione del valore della funzione: $f(x_k+1)<f(x_k)$.
- $t_k$ **passo o step-size:** è uno **scalare positivo** che definisce la **lunghezza** dello spostamento lungo la direzione $p_k$. La sua scelta è cruciale per garantire sia la convergenza che la velocità dell'algoritmo.

La sezione successiva si concentra proprio sul primo di questi elementi cruciali: **come verificare** che la direzione $p$ scelta porti effettivamente a una discesa del valore di $f$.

---

# Verificare la direzione di discesa in $\bar{x}$

Dati: $t \text{: la lunghezza del passo}, \bar{x}, p \text{ la direzione}$

1. Calcolare $\nabla f( \bar{x})$ e $\real ^n$,
2. Valutare il segno del prodotto scalare:
$p^t \nabla
f(x) = \begin{cases}
>0 & \text{discesa}\\
<0 & \text{salita }\\
=0 & \text{direzione orizzontale (tangente a curva di livello)}

\end{cases}$

## Scelta direzione di discesa

Si sceglie come direzione il **negativo del gradiente** (o antigradiente), nota come direzione di massima discesa:

$$
p_k = - \nabla f(x_k)
$$

Verifichiamo analiticamente che questa scelta garantisca sempre una discesa (o nullità):

$$
p_k^t \nabla f(x) = - \nabla f(x_k)^t\nabla f(x_k)<0
$$

Poiché la norma al quadrato di un vettore è sempre $≥0$, il risultato con il segno meno davanti è sempre $≤0$:

- $<0$: se $∇f(x_k)=0$, confermando che ci muoviamo in discesa;
- $=0$: se $∇f(x_k)=0$, il che implica che siamo già in un punto stazionario.

## 🔢 Esempio Numerico

Consideriamo una funzione $f$ e un punto $\bar{x}$ nello spazio bidimensionale $\real ^2$.

### 1. Dati della Funzione e Punto

- **Funzione:** $f(x_1,x_2)=x^1_2+2x^2_2$
- **Punto corrente:** $\bar{x}=\left(
\begin{array}{r}
2 \\
1
\end{array}
\right)$
- **Direzione testata:** $p = \left(
\begin{array}{r}
-1 \\
-1
\end{array}
\right)$

### 2. Calcolo del Gradiente $∇f(\bar{x})$

Il gradiente $∇f$ è il vettore delle derivate parziali:

$\nabla f(x_1, x_2) = \begin{pmatrix}
\frac{\partial f}{\partial x_1} \\
\frac{\partial f}{\partial x_2}
\end{pmatrix} = \begin{pmatrix}
2x_1 \\
4x_2
\end{pmatrix}$

Valutiamo il gradiente nel punto $\bar{x}$:

$\nabla f(\bar{x}) = \nabla f(2, 1) = \begin{pmatrix}
2(2) \\
4(1)
\end{pmatrix} = \begin{pmatrix}
4 \\
4
\end{pmatrix}$

### 3. Calcolo della Derivata Direzionale $p^T∇f(\bar{x})$

La derivata direzionale è il prodotto scalare tra la direzione p e il gradiente $∇f(\bar{x})$.

$$
p^T \nabla f(\bar{x}) = \begin{pmatrix} -1 & -1 \end{pmatrix} \begin{pmatrix} 4 \\ 4 \end{pmatrix} = (-1)(4) + (-1)(4) = -4 - 4 = -8
$$

### 4. Conclusione

- **Risultato:** $p^T∇f(\bar{x})=−8$
- **Interpretazione:** Poiché −8 è $<0$, la direzione $p=(−1−1)$ è una **direzione di discesa** per la funzione $f$ nel punto $\bar{x}$. Muovendosi in quella direzione, il valore della funzione diminuirà.

<aside>
💡

### Verifica della Massima Discesa

Se avessimo scelto la direzione di massima discesa $(p_{MD}=−∇f(\bar{x}))$:

$$
p_{MD} = - \begin{pmatrix} 4 \\ 4 \end{pmatrix} = \begin{pmatrix} -4 \\ -4 \end{pmatrix}
$$

Il prodotto scalare (massima pendenza) sarebbe:

$$
p_{MD}^T \nabla f(\bar{x}) = \begin{pmatrix} -4 & -4 \end{pmatrix} \begin{pmatrix} 4 \\ 4 \end{pmatrix} = -16 - 16 = -32
$$

Il valore −32 è più negativo di −8, il che conferma che la direzione di massima discesa porta alla **diminuzione più rapida** del valore della funzione, come atteso.

</aside>

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di codice
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/2/2.py|Homeworks/2/2.py]] — Script homework 2: ottimizzazione non vincolata e discesa del gradiente
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/2/Ottimizzazione.ipynb|Homeworks/2/Ottimizzazione.ipynb]] — Notebook Jupyter homework 2: studio e test di algoritmi di ottimizzazione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/Ottimizzazione/metodoGradiente.py|metodoGradiente.py]] — Discesa del gradiente con backtracking
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/Ottimizzazione/metodoGradiente2.py|metodoGradiente2.py]] — Variante discesa del gradiente con criteri di arresto
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/metodogradientesing.py|codiceProf/metodogradientesing.py]] — Codice docente: discesa del gradiente