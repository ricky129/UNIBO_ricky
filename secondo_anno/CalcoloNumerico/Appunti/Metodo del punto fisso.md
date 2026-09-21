[[UNIBO_ricky/secondo_anno/CalcoloNumerico/Appunti/Calcolo numerico|← Calcolo Numerico]]

Date: November 30, 2025
Created by: Riccardo Marchesini
Last updated time: February 6, 2026 9:55 AM

# Il problema

Il metodo del punto fisso serve per trovare una radice (o zero) di una funzione $f(x)=0$ trasformando l'equazione in una forma equivalente (trovare una soluzione di) $x = g(x)$, cioè un punto fisso della funzione $g(x)=x − f (x)Φ(x)$.

![image.png](Metodo%20del%20punto%20fisso/image.png)

Ovvero, se $x \in [a,b] \land Φ(x)$ t.c.:

- $f(x) = 0$;
- $0 < |Φ(x)| < ∞$;

$\implies$$g(x)=x$ .

---

# Teoremi

## Premesse generali

Sia:

$$
g([a,b])⊆[a,b] \land g∈C([a,b]).
$$

$$
∃L∈[0,1)t.c.∣g(x)−g(y)∣≤L∣x−y∣∀x,y∈[a,b]
$$

In altre parole, la distanza $∣g(x)−g(y)∣$ tra le immagini dei due punti è minore o uguale a $L$ volte la distanza $∣x−y∣$ tra i punti originali, ossia **g è una contrazione in $[a,b]$**…

<aside>
💡

Posso verificare che $g$ sia una contrazione anche con $|g’(x)|≤L<1$.

Per ottenere $L$ bisogna calcolare il massimo del modulo della derivata prima di $g$ sull’intervallo $[a,b]$: questo massimo sarà $L$, purché sia $<1$.

</aside>

## Teorema di esistenza e unicità del punto fisso nel modello continuo

Date le premesse definite precedentemente,

$$
\implies \exists! x^* \in g(x) \in [a,b]
$$

Data una approssimazione iniziale $x_0$ di $x^*$ in $[a,b]$ si genera una successione $\{x_k\}$ di iterati $x_k$:

$$
x_{k+1} = g(x_k)
$$

il processo algebrico di iterazione per trovare una soluzione di un'equazione può essere visualizzato graficamente come una successione di segmenti che si alternano tra orizzontali e verticali, che convergono verso il punto soluzione (vedi implementazione e visualizzazione grafica in [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/ZeriDiFunzione/fixed_point.py|fixed_point.py]] e [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/ZeriDiFunzione/fixed_point2.py|fixed_point2.py]]).

![image.png](Metodo%20del%20punto%20fisso/image%201.png)

## Teorema di convergenza globale del metodo della approssimazioni successive

Date le premesse definite precedentemente,

$$
\implies \forall x_0\in [a,b], \lim_{k \to \infty} \{x_k\} = x^*
$$

## Stima a priori dell’errore

Dal teorema ho come risultato, inoltre, la stima a priori dell’errore:

$$
|x_k − x^∗| ≤ \frac {L^k}{1-L}|x_1 − x_0|
$$

Fornisce un **limite superiore** all'errore assoluto che commetti quando approssimi la soluzione esatta $x^∗$ con l'iterato $x_k$. Di conseguenza:

- **garantisce la convergenza**: poiché $L\in[0,1),\lim\limits_{k\to \infin}L^k=0$. Di conseguenza, il limite superiore tende a zero:
    
    $$
    \lim_{k\to\infin}(\frac{L}{1-L}|x_1-x_0|)=0
    $$
    
    Questo conferma rigorosamente il teorema, dimostrando che l’errore $|x_k-x^*|$ deve tendere a zero, e quindi $x_k\to x^*$.
    
- **criterio di arresto → determinazione di k:** Se hai un errore tollerabile $\epsilon$ desiderato, puoi usare la stima a priori per calcolare il numero minimo di iterazioni $k$ necessarie. Devi imporre:
    
    $$
    |x_k-x^*|\leq\frac{L^k}{1-L}|x_1-x_0|\leq\epsilon
    $$
    
    Risolvendo per $k$ si può trovare il $k$ minimo da usare nell’algoritmo, per garantire la precisione $\epsilon$ prima di iniziare il calcolo iterativo.
    

## Teorema di convergenza locale

Date le premesse definite precedentemente e:

- sia $x^∗$ il punto fisso garantito dal [teorema di esistenza](Metodo%20del%20punto%20fisso.md);
- $\exists Iρ=[x^∗−ρ,x^∗+ρ]⊆[a,b]$;
- $g(Iρ)⊆Iρ$ (stabilità locale)

$$
\implies \forall x_0 \in I_\rho, \{x_k\} \text{ è ben definita in }I_\rho
$$

Ovvero **tutti i termini della successione ${x_k}$ rimangono confinati nell'intervallo $I_ρ$**, assicurando che le iterazioni possano proseguire indefinitamente senza problemi di dominio. 

---

# Come ottengo g(x) a partire da f(x)?

Il modo in cui si ottiene $g(x)$ a partire da $f(x)$ non è unico; ci sono diverse possibili manipolazioni algebriche per isolare la $x$.

### Dalla Definizione all'Intersezione Grafica

La condizione $x^∗=g(x^∗)$ significa che, per un certo valore $x^∗$ (la soluzione), l'input della funzione è uguale all'output.

Per visualizzare questa uguaglianza in un piano cartesiano, consideriamo due funzioni separate che rappresentano i due lati dell'equazione $x=g(x)$:

- Lato Sinistro (LHS): Definiamo la funzione $y_1(x)$ che restituisce l'input stesso.
    
    $y_1(x)=x$
    
    La rappresentazione grafica di $y_1(x)=x$ è una retta passante per l'origine con pendenza 1, ovvero la bisettrice del primo e terzo quadrante ($45^∘$). Questa è la retta $y=x$.
    
- Lato Destro (RHS): Definiamo la funzione $y_2(x)$ che è la nostra funzione di iterazione.
    
    $y_2(x)=g(x)$
    

Cercare la soluzione $x^∗$ dell'equazione $x=g(x)$ è equivalente a cercare il punto in cui $y_1(x)=y_2(x)$.

**Il punto in cui $y_1(x)$ incontra $y_2(x)$ è l’intersezione tra $y=x$ e $y=g(x)$, ovvero $x^*$.**

Le due tecniche più comuni per trasformare $f(x) = 0$ in $x = g(x)$ sono:

## 1. Manipolazione Algebrica Diretta (Isolamento di $x$);

Se l'equazione $f(x)=0$ è di una forma che permette di isolare facilmente una $x$ in uno dei termini, si ottiene direttamente $x = g(x)$.

**Esempio**: Data l'equazione $f(x) = x^3 + 4x - 10 = 0$.

- Si può isolare la $x$ dal termine $4x$:
    
    $4x = 10 - x^3$
    
    $x = \frac{10 - x^3}{4}$
    
- In questo caso, la funzione di iterazione è $g(x) = \frac{10 - x^3}{4}$.

## 2. Aggiunta/Sottrazione del Termine $x$ (Metodo di Iterazione)

Questa è la tecnica più generale e consiste nell'aggiungere $x$ a entrambi i lati dell'equazione $f(x) = 0$:

$x + f(x) = x + 0$

$x = x + f(x)$

- La funzione di iterazione è quindi $g(x) = x + f(x)$.

Variazione: Si può anche moltiplicare $f(x)$ per una costante non nulla $\alpha$ e poi aggiungere $x$:

$x = x + \alpha f(x)$

- In questo caso, $g(x) = x + \alpha f(x)$. La scelta di $\alpha$ è cruciale per la convergenza del metodo.

## ⚠️ Condizione Cruciale: La Convergenza

Non tutte le $g(x)$ ottenute funzionano. Il fattore più importante è la condizione di convergenza: l'iterazione $x_{n+1} = g(x_n)$ converge al punto fisso $x^*$ (la radice di $f(x)$) se, nell'intorno della radice $x^*$, la derivata prima di $g(x)$ ha un modulo minore di 1:

$|g'(x)| < 1$ vicino alla soluzione.

In pratica, tra le molte possibili $g(x)$, si deve scegliere quella per cui, nell'intervallo dove si presume ci sia la radice, $|g'(x)|$ è il più piccolo possibile (idealmente vicino a zero) per garantire una convergenza rapida e stabile.

## 📚 Esempio per Chiarire

Data l'equazione $f(x) = x^2 - 2x - 3 = 0$. La radice esatta è $x=3$.

1. Possibilità A (Manipolazione):
    
    $x^2 = 2x + 3$
    
    $x = \sqrt{2x + 3}$
    
    - $g_1(x) = \sqrt{2x + 3}$
    - Derivata: $g'_1(x) = \frac{1}{\sqrt{2x + 3}}$.
    - Valutata in $x=3$: $|g'_1(3)| = \frac{1}{\sqrt{9}} = \frac{1}{3}$. Poiché $\frac{1}{3} < 1$, questa iterazione converge.
2. Possibilità B (Manipolazione):
    
    $x^2 - 3 = 2x$
    
    $x = \frac{x^2 - 3}{2}$
    
    - $g_2(x) = \frac{x^2 - 3}{2}$
    - Derivata: $g'_2(x) = x$.
    - Valutata in $x=3$: $|g'_2(3)| = 3$. Poiché $3 > 1$, questa iterazione diverge.

La $g(x)$ si ottiene quindi tramite manipolazione algebrica di $f(x)$, ma la scelta corretta dipende dalla successiva verifica della condizione $|g'(x)| < 1$

---

# Come decido $a$ e $b$?

Nel Metodo del Punto Fisso (o iterazione $x_{k+1} = g(x_k)$), l'obiettivo di trovare $a$ e $b$ non è incapsulare la radice (bracketing) come nel metodo di bisezione, ma definire un intervallo ${[a, b]}$ in cui sono soddisfatte le due condizioni matematiche che garantiscono la convergenza, definire il dominio di visualizzazione del grafico e scegliere il punto iniziale $x_0$ `x_k=a`.

## 📝 1. Le Due Condizioni Essenziali di Convergenza

Per trovare lo zero di $f(x)$ tramite la forma di punto fisso $x = g(x)$, bisogna trovare un intervallo $[a, b]$ in cui la funzione di iterazione $g(x)$ rispetta:

| **Condizione** | **Descrizione** | **Significato** |
| --- | --- | --- |
| **1. Chiusura (Esistenza)** | $g(x) \in [a, b]$ $\forall$$x \in [a, b]$. | Se si parte dentro l'intervallo, la prossima iterazione resta dentro l'intervallo. |
| **2. Contrazione (Convergenza)** | $\mathbf{|g'(x)| \leq L < 1,\forall x \in [a, b]}$ | La successione convergerà. |

## 🛠️ 2. Procedura

### Passo A: Analisi Teorica della Contrazione

Studiare la derivata di $g(x)$ per capire dove $|g'(x)| < 1$.

Per la tua funzione: $g(x) = \ln(x+1)$

1. Calcola la Derivata: $g'(x) = \frac{d}{dx} \ln(x+1) = \frac{1}{x+1}$.
2. Imponi la Contrazione: Devi trovare $x$ tale che $|\frac{1}{x+1}| < 1$.
    - Poiché il dominio di $f(x)$ è $x > -1$, e vicino allo zero $x+1 > 0$, l'equazione si semplifica in $\frac{1}{x+1} < 1$.
    - Questa disuguaglianza è soddisfatta per $x > 0$.

Conclusione: La convergenza, o contrazione, è garantita solo se scegli un intervallo $[a, b]$ e un punto di partenza $x_0$ tale che $x > 0$.

### Passo B: Visualizzazione grafica: localizzazione e controllo chiusura

Una volta individuata la regione di convergenza, $x > 0$ in questo caso, si usa il grafico per affinare l'intervallo e per verificare la condizione di chiusura.

**Obiettivo:** Trovare l'intersezione tra $y=x$, ovvero la retta verde nel codice, e $y=g(x)$, ovvero la curva rossa.

1. **Definisci un Intervallo di Plot Iniziale**: Poiché la radice è $x=0$ (dalla soluzione algebrica di g(x), $g(x)$$x = ln(x+1)$) e la convergenza è a destra, da $x>0$, bisogna provare un intervallo piccolo che includa l'origine:
    
    ```python
    a = -0.5  # Inclusione nel dominio (x > -1)
    b = 1.0   # Intervallo positivo sufficiente
    x = np.linspace(a, b) per il plot
    ```
    

In poche parole, una volta che trovo la "disequazione" che mi dice dove cercare, in questo caso $x>0$, devo scegliere dei valori poco dopo questo valore.

1. **Analisi del Grafico**: Osservando il grafico, si vede che l'intersezione è in $x=0$.
2. **Verifica Chiusura (Visiva)**: Per un intervallo $[a, b]$ la condizione $g([a, b]) \subseteq [a, b]$ è soddisfatta se la curva rossa $y=g(x)$ si trova interamente all'interno del quadrato definito da $x=a$, $x=b$, $y=a$ e $y=b$.
    - In questo caso, per $[0.01, 0.5]$ la condizione è soddisfatta se la curva rossa (per $x>0$) sta sotto la retta $y=x$.

### Passo C: Scelta Finale per lo Script

Per trovare lo zero $x=0$, bisogna partire da un punto $x_0$ leggermente positivo per garantire la convergenza, ovvero dove $|g'(x)| < 1$.

Per lo script `fixed_point2.py`, un set di parametri validi per visualizzare la convergenza è:

```python
g=g_1
# Intervallo per il plot
a=0.01   # Parte leggermente a destra dell'origine per garantire |g'(x)| < 1
b=1.0
x=np.linspace(a,b)
iterations=10

# Inizia da sinistra (x_k=a), garantendo un punto di partenza > 0
x_k=a
# ... resto del codice ...
```

Partendo da $x_0 = 0.01$, ovvero `a`, l'iterazione convergerà rapidamente a $x \approx 0$. 

---

# Codice

```python
import numpy as np
from matplotlib import pyplot as plt
from numpy import ???

def f_1(x): return ???
def g_1(x): return ???
"""
Dominio della funzione iniziale f(x) = ???
g'(x) = ???
|g'(x)|<1 per ??? <- condizione e.g., x > 0
"""

g=g_1
a=???
b=???
x=np.linspace(a,b)
iterations=???

# Inizia da sinistra

x_k=a
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

ax1.set_title("iterazioni di punto fisso")
ax1.plot(x,x,'g', label='y=x')
ax1.plot(x,g(x),'r', label='g(x)')
ax1.plot(x, f_1(x), 'm', label='f(x)') # Plot f(x)
ax1.legend()

f_abs_values = [] # Initialize list to store |f(x_k)|

for k in range(iterations):
     g_x_k=g(x_k)
     ax1.plot([x_k,x_k], [x_k,g(x_k)],'b')
     x_k_plus_1=g(x_k)
     # collega il nuovo x_k sulla retta y=x
     ax1.plot([x_k,g(x_k)],[x_k_plus_1,x_k_plus_1],'b')
     x_k=x_k_plus_1
     f_abs_values.append(abs(f_1(x_k))) # Store |f(x_k)|
     print(f"x_{k+1}={x_k_plus_1}")

ax2.set_title("|f(x_k)| per iterazione")
ax2.plot(range(iterations), f_abs_values, 'c-')
ax2.set_xlabel("Iterazione")
ax2.set_ylabel("|f(x_k)|")
ax2.set_yscale('log') # Use log scale for better visualization of convergence

plt.tight_layout() # Adjust layout to prevent overlap
plt.show()
```

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di codice
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/ZeriDiFunzione/fixed_point.py|fixed_point.py]] — Implementazione base punto fisso con grafici
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/python/ZeriDiFunzione/fixed_point2.py|fixed_point2.py]] — Variante punto fisso con visualizzazione delle iterazioni
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/zeri/fixed_point.py|codiceProf/zeri/fixed_point.py]] — Implementazione docente punto fisso 1
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/zeri/fixed_point2.py|codiceProf/zeri/fixed_point2.py]] — Implementazione docente punto fisso 2
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/altro/punto_fisso.py|altro/punto_fisso.py]] — Altra implementazione punto fisso
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/1/1.py|Homeworks/1/1.py]] — Script homework 1: zeri di funzione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/1/zeri.ipynb|Homeworks/1/zeri.ipynb]] — Notebook Jupyter homework 1: studio numerico e convergenza