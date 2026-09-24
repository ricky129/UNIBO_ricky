[[UNIBO_ricky/secondo_anno/Calcolo Numerico/Appunti/Calcolo numerico|← Calcolo Numerico]]

Date: December 8, 2025
Created by: Riccardo Marchesini
Last updated time: December 15, 2025 4:39 PM

# ATTENZIONE!!

> Scrivendo questa pagina mi sono reso conto che il lucido caricato su virtuale (chiaramente la versione senza “appunti” della prof, è perfetto e non ha bisogno di essere trasposto/sintetizzato/modificato. Perciò questo riassunto si ferma qua, il resto è sul lucido. Continua, però, nella prossima pagina la sezione sulle [condizioni di ottimalità.](Ottimizzazione%20non%20vincolata.md)
> 

[view.php?id=2127665](https://virtuale.unibo.it/mod/resource/view.php?id=2127665)

---

## Gradiente e derivate parziali di una $f$

$$
\nabla f(x):\real^n \to R^n
$$

Vettore che contiene tutte le **derivate parziali di** $f$, ovvero le derivate della funzione ottenute **mantenendo costanti tutte le variabili tranne una**.

<aside>
💡

Il numero di derivate parziali che possono esistere in un punto per una funzione è esattamente uguale al **numero di dimensioni** del suo dominio (ovvero, il numero di variabili indipendenti).

</aside>

$$
\nabla f(x^*) = (\frac{\partial f}{\partial x_1}(x^*), \frac{\partial f}{\partial x_2}(x^*)\text{, ..., }\frac{\partial f}{\partial x_n}(x^*))
$$

Esempio:

$$
f(x_1, x_2)
=x^2_1 + x^2_2 \\ \nabla f(x)=(2x_1, 2x_2) 
$$

Come calcolo $\frac{\partial f}{\partial x}$?

$$
\frac{\partial f}{\partial x}(x_1)=\text { calcolo solo } \frac{\mathrm{d}x_1}{\mathrm{d}x} \text{ e tutto il resto è una costante.}
$$

$$
\text {gradiente di $$f$$ nei punti 1 e 2 -> } \nabla f(1, 2) = (2, 4) \in \real^2
$$

## Differenziabilità

$f$ è **differenziabile** in un punto $x^*$: $f \in \mathcal{D}(x^*)$ sse le sue $\frac{\partial f}{\partial x^*}$ formano un piano tangente.

Il gradiente $\nabla f(x^*) = (\frac{\partial f}{\partial x_1}(x^*), \frac{\partial f}{\partial x_2}(x^*)\text{, ..., }\frac{\partial f}{\partial x_n}(x^*))$ è il vettore che ha come componenti le derivate parziali delle forme delle funzioni calcolate nel punto $x$.

E.g., per $f(x,y)$ nel punto $P=(1;2), \nabla f(P)=(\frac{\partial f}{\partial x}(1;2), \frac{\partial f}{\partial y}(1;2))$.

## Cosa rappresenta?

- **Direzione**: $\nabla$ punta nella direzione di max. pendenza;
- **Modulo**: la lunghezza del vettore gradiente $||\nabla f(x)||$ indica quanto è rigida la pendenza nel punto puntato.z

---

# Funzioni di differenziabilità

$f:\real ^n \to \real \in \mathcal{D}(x^*)$ se $\exists \mathcal {L}: \real ^n \to \real :$

$$
\lim_{h \to 0} \frac{f(x^* + h) - f(x^*) - \mathcal {L}(h)}{||h||} = 0
$$

$$
\implies \text {Tutte le } \frac{\partial f}{\partial x} \text { di } f \text { in } x^* \text { esistono;}
$$

$$
\text {Se } f \in \mathcal{D} (x^*) \implies f \in C(x^*)
$$

## Condizione sufficiente per la derivabilità

$$
(∃I(x^*)|∀i,\frac{∂x}{∂x_i}∈C(I(x^∗)))⟹f∈D(x^∗)
$$

Ovvero, se le derivate parziali esistono in un intorno di $x^*$ *e sono continue in* $x^*$ allora $f$  è differenziaile in $x^*$.

# Minimi locali/globali

![image.png](UNIBO_ricky/secondo_anno/Calcolo%20Numerico/Appunti/Riassunto%20di%20notazioni%20[discontinued]/image.png)

![image.png](UNIBO_ricky/secondo_anno/Calcolo%20Numerico/Appunti/Riassunto%20di%20notazioni%20[discontinued]/image%201.png)

# Regola della catena multivariata

## Regola della Catena (Chain Rule)

La regola della catena è uno strumento fondamentale del calcolo differenziale e viene applicata in questo contesto per derivare una funzione composta, come $\phi(\alpha)$.

### Che cos'è?

La regola della catena serve per calcolare la derivata di una **funzione composta** $h(t) = f(g(t))$, dove l'input di $f$ è a sua volta una funzione $g$.

In generale, per funzioni a una variabile:

$$

\frac{d h}{d t} = \frac{d f}{d g} \cdot \frac{d g}{d t}

$$

### Come viene applicata nella Ricerca in Linea?

Nella ricerca in linea, la funzione obiettivo è $\phi(\alpha) = f(\mathbf{x}(\alpha))$, dove:

- La funzione "esterna" è la funzione obiettivo $f(\mathbf{x})$;
- La funzione "interna" è l'iterazione che definisce $\mathbf{x}$ in funzione di $\alpha$: $\mathbf{x}(\alpha) = x_k + \alpha p_k$.

Vogliamo calcolare la derivata di $\phi(\alpha)$ rispetto ad $\alpha$: $\phi'(\alpha)$. Usiamo la versione multivariata della regola della catena:

$$

\phi'(\alpha) = \frac{d}{d\alpha} f(\mathbf{x}(\alpha)) = \left(\nabla f(\mathbf{x}(\alpha))\right)^T \cdot \frac{d \mathbf{x}}{d \alpha}
$$

1. **Calcoliamo** $\frac{d \mathbf{x}}{d \alpha}$**:** La derivata di $\mathbf{x}(\alpha) = x_k + \alpha p_k$ rispetto ad $\alpha$ è semplicemente la direzione $p_k$, poiché $x_k$ è una costante vettoriale e $p_k$ è costante:
    
    $$
    \frac{d \mathbf{x}}{d \alpha} = p_k
    $$
    
2. **Sostituiamo:**
    
    $$
    	
    \phi'(\alpha) = \nabla f(x_k + \alpha p_k)^T p_k
    
    $$
    
3. **Applichiamo la Condizione di Stazionarietà:** Per la ricerca esatta, imponiamo $\phi'(\alpha_k) = 0$:
    
    $$
    	
    \phi'(\alpha_k) = \nabla f(x_k + \alpha_k p_k)^T p_k = 0
    $$
    
4. **Notazione finale:** Poiché $x_k + \alpha_k p_k = x_{k+1}$, otteniamo la condizione fondamentale:
    
    $$
    	
    \nabla f(x_{k+1})^T p_k = 0
    
    $$
    

Quindi, la regola della catena ci permette di trasformare la condizione unidimensionale $\phi'(\alpha_k)=0$ nella condizione vettoriale che il gradiente al nuovo punto è ortogonale alla direzione percorsa.

**CONTINUA SUL PDF:**

[view.php?id=2127665](https://virtuale.unibo.it/mod/resource/view.php?id=2127665)