# Backpropagation
Durante l'addestramento, un batch attraversa la rete nel **forward pass**. La rete calcola le attivazioni e produce una predizione, che viene confrontata con il valore atteso per calcolare la funzione di errore $E$. Nel **backward pass**, la backpropagation calcola come l'errore dipende dai parametri, procedendo dall'output verso i primi strati e applicando la regola della catena. I gradienti ottenuti servono ad aggiornare i pesi, per esempio con la discesa del gradiente.
La backpropagation si usa durante l'addestramento, non durante l'inferenza, quando basta il forward pass per produrre una predizione. Per calcolare i gradienti si conservano le attivazioni intermedie ottenute durante il forward pass. I calcoli del backward pass sono operazioni su vettori e matrici, adatte a essere parallelizzate su GPU.
![[Pasted image 20261113153715.png]]
Il diagramma mostra una rete con tre livelli che convergono in un neurone di output.
## La funzione calcolata dalla rete
La rete applica ripetutamente la trasformazione di ciascun livello, dalla prima attivazione fino all'output:
$$
a^0=x,\qquad
a^l=\sigma(W^l a^{l-1}+b^l).
$$
Per esempio, una rete a tre livelli calcola:
$$
a^3=\sigma\left(W^3\sigma\left(W^2\sigma(W^1x+b^1)+b^2\right)+b^3\right).
$$
Questa composizione esplicita il forward pass: l'uscita di ogni livello diventa l'ingresso del successivo. La backpropagation calcola poi all'indietro le derivate attraverso gli stessi livelli.
## Notazione
Per il livello $l$:
$$
z^l=W^l a^{l-1}+b^l,\qquad a^l=\sigma(z^l),
$$
dove $a^{l-1}$ è il vettore delle attivazioni del livello precedente, $W^l$ è la matrice dei pesi, $b^l$ è il vettore dei bias e $z^l$ è il vettore degli input pesati. L'input della rete è $a^0=x$. La funzione $\sigma$ è l'attivazione applicata elemento per elemento. Vedi anche [[8. Expressiveness#Le funzioni di attivazione|le funzioni di attivazione]].
## Derivate e regole di backpropagation
Data una funzione di errore $E$, per ogni livello si definisce il vettore delle derivate parziali:
$$
\delta^l=\frac{\partial E}{\partial z^l}.
$$
La componente $\delta_j^l$ misura la sensibilità dell'errore complessivo $E$ a una variazione dell'input pesato $z_j^l$ del neurone $j$. Per esempio, un valore assoluto grande indica che una piccola variazione di $z_j^l$ può cambiare molto l'errore. In questo senso il delta dà un'indicazione del contributo del neurone all'errore, ma non è una misura diretta dello scarto tra la sua uscita e il target.
La slide 30 riassume il calcolo dei delta e dei gradienti dei parametri:
$$
\text{BP1}\qquad
\delta^L=\nabla_{a^L}E\odot\sigma'(z^L)
$$
$$
\text{BP2}\qquad
\delta^l=(W^{l+1})^\mathsf{T}\delta^{l+1}\odot\sigma'(z^l)
$$
$$
\text{BP3}\qquad
\frac{\partial E}{\partial b_j^l}=\delta_j^l
$$
$$
\text{BP4}\qquad
\frac{\partial E}{\partial w_{jk}^l}=a_k^{l-1}\delta_j^l
$$
Qui $L$ è il livello di output, $\nabla_{a^L}E$ è il vettore delle derivate, ovvero il gradiente, dell'errore rispetto alle attivazioni finali e $\odot$ indica il [prodotto di Hadamard](https://en.wikipedia.org/wiki/Hadamard_product_(matrices)), cioè la moltiplicazione elemento per elemento. Il peso $w_{jk}^l$ collega il neurone $k$ del livello precedente al neurone $j$ del livello $l$.
**BP1, delta del livello di output.** La regola moltiplica il gradiente della loss rispetto alle attivazioni finali per la derivata dell'attivazione. Il risultato $\delta^L$ è la sensibilità della loss agli input pesati $z^L$ dell'ultimo livello.
**BP2, propagazione ai livelli precedenti.** Nel forward pass, $W^{l+1}$ collega il livello $l$ al livello successivo $l+1$, perché $z^{l+1}=W^{l+1}a^l+b^{l+1}$. Nel backward pass, la trasposta $(W^{l+1})^\mathsf{T}$ riporta il gradiente dal livello $l+1$ al livello $l$: combina i delta dei neuroni successivi secondo i pesi delle connessioni che li collegano ai neuroni correnti. Poi il prodotto di Hadamard con $\sigma'(z^l)$ tiene conto della derivata locale dell'attivazione. In componenti:
$$
\delta_j^l=\sigma'(z_j^l)\sum_r w_{rj}^{l+1}\delta_r^{l+1},
$$
dove $r$ indica i neuroni del livello successivo e $w_{rj}^{l+1}$ è il peso dal neurone $j$ del livello $l$ al neurone $r$ del livello $l+1$.
Per vedere il passaggio dal livello di output al penultimo, si pone $l=L-1$ in BP2:
$$
\delta^{L-1}=(W^L)^\mathsf{T}\delta^L\odot\sigma'(z^{L-1}).
$$
**Per ottenere il vettore delta** $\delta^{L-1}$ **del layer corrente** $L-1$**, si moltiplica la matrice dei pesi trasposta del layer successivo** $L$ **per il vettore delta dello stesso layer successivo** $L$**, e si esegue il prodotto di Hadamard con la derivata della funzione di attivazione calcolata sull'ingresso pesato** $z^{L-1}$ **del layer corrente.**

Si ottiene il vettore delle derivate dell'errore rispetto agli input pesati del penultimo livello, $\delta^{L-1}=\frac{\partial E}{\partial z^{L-1}}$. BP2 si riapplica poi ai livelli precedenti fino al primo.
**BP3 e BP4, gradienti dei parametri.** Una volta calcolato il delta di un livello, BP3 dà il gradiente rispetto al bias di ciascun neurone, mentre BP4 dà quello rispetto ai pesi che arrivano a quel neurone. Questi gradienti indicano come aggiornare i parametri per ridurre la loss.
## Backpropagation e scomparsa del gradiente
La BP2 mostra che il gradiente di un livello dipende da quello del livello successivo, dalla matrice dei pesi e dalla derivata dell'attivazione. Nella sigmoide, $\sigma'(z)=\sigma(z)(1-\sigma(z))$ e quindi $0\le \sigma'(z)\le 0{,}25$. Nei livelli in cui la sigmoide è satura, la derivata è vicina a zero; propagando il gradiente attraverso molti livelli, i fattori piccoli possono contribuire alla **scomparsa del gradiente**, rendendo l'aggiornamento dei primi strati molto debole. Non dipende soltanto dalla sigmoide: anche i pesi influenzano il gradiente. ReLU può attenuare il problema per i neuroni attivi, ma il gradiente è nullo per input negativi.