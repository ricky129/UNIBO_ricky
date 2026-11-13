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
Data una funzione di errore E, per per ogni livello si definisce il seguente vettore di derivate parziali:
$$
\delta^l=\frac{\partial E}{\partial z^l}.
$$
La componente $\delta_j^l$ misura quanto cambia l'errore al variare dell'input pesato $z_j^l$ del neurone $j$. La slide 30 riassume il calcolo dei delta e dei gradienti dei parametri:
$$
\text{(BP1)}\qquad
\delta^L=\nabla_{a^L}E\odot\sigma'(z^L)
$$
$$
\text{(BP2)}\qquad
\delta^l=(W^{l+1})^\mathsf{T}\delta^{l+1}\odot\sigma'(z^l)
$$
$$
\text{(BP3)}\qquad
\frac{\partial E}{\partial b_j^l}=\delta_j^l
$$
$$
\text{(BP4)}\qquad
\frac{\partial E}{\partial w_{jk}^l}=a_k^{l-1}\delta_j^l
$$
Qui $L$ è il livello di output, $\nabla_{a^L}E$ è il vettore delle derivate dell'errore rispetto alle attivazioni finali e $\odot$ indica il [prodotto di Hadamard](https://en.wikipedia.org/wiki/Hadamard_product_(matrices)), cioè la moltiplicazione elemento per elemento. Il peso $w_{jk}^l$ collega il neurone $k$ del livello precedente al neurone $j$ del livello $l$.
**Idea da ricordare:** BP1 calcola il delta del livello di output; BP2 lo propaga a ritroso attraverso i pesi e la derivata dell'attivazione. BP3 e BP4 usano quel delta per ottenere le derivate rispetto a bias e pesi. Per l'esame è importante capire questa relazione e il ruolo della regola della catena, non memorizzare la dimostrazione o svolgere prodotti numerici matrice-vettore.
## Backpropagation e scomparsa del gradiente
La BP2 mostra che il gradiente di un livello dipende da quello del livello successivo, dalla matrice dei pesi e dalla derivata dell'attivazione. Nella sigmoide, $\sigma'(z)=\sigma(z)(1-\sigma(z))$ e quindi $0\le \sigma'(z)\le 0{,}25$. Nei livelli in cui la sigmoide è satura, la derivata è vicina a zero; propagando il gradiente attraverso molti livelli, i fattori piccoli possono contribuire alla **scomparsa del gradiente**, rendendo l'aggiornamento dei primi strati molto debole. Non dipende soltanto dalla sigmoide: anche i pesi influenzano il gradiente. ReLU può attenuare il problema per i neuroni attivi, ma il gradiente è nullo per input negativi.