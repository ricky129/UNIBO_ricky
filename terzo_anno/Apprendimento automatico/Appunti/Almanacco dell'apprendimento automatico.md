---
tags:
  - apprendimento-automatico
  - almanacco
---

# Almanacco dell'apprendimento automatico

Elenco ordinato dei termini di apprendimento automatico presenti negli appunti, organizzati secondo la progressione dei capitoli dal 1 al 13.

## 1. [[1. Regressione lineare]]

- **Regressione lineare**: modello che quantifica una relazione continua tra una o più feature di input $x = (x_1, \dots, x_n)$ e una variabile target continua $y \in \mathbb{R}$, tramite la combinazione lineare $\hat{y} = w_0 + w^\mathsf{T}x = w_0 + \sum_{i=1}^n w_i x_i$. Non cerca un iperpiano di separazione tra classi.
- **Variabile target (output continuo)**: grandezza reale $y \in \mathbb{R}$ che il modello di regressione deve approssimare e predire.
- **Feature (di input)**: proprietà o caratteristiche $x = (x_1, \dots, x_n)$ utilizzate come ingresso per descrivere gli esempi.
- **Funzione di loss (funzione di costo)**: misura che quantifica l'errore durante l'addestramento confrontando i valori predetti $\hat{y}$ con i valori reali $y$.
- **MSE (Mean Squared Error / Errore quadratico medio)**: media dei quadrati delle differenze tra valori reali e predetti, $J(w) = \frac{1}{N}\sum_{j=1}^{N}(y^{(j)} - \hat{y}^{(j)})^2$. Usata sia come funzione di loss sia come metrica di valutazione; penalizza severamente gli scarti grandi e gli outlier.
- **Soluzione in forma chiusa (Equazione normale / Minimi quadrati ordinari)**: formula analitica esplicita che calcola direttamente i parametri ottimali senza metodi iterativi: $w^* = (X^\mathsf{T}X)^{-1}X^\mathsf{T}y$.
- **Discesa del gradiente**: algoritmo iterativo di ottimizzazione impiegato per minimizzare la funzione di costo quando il calcolo analitico (es. inversione di matrici di grandi dimensioni) è troppo oneroso o non esiste una soluzione in forma chiusa.
- **MAE (Mean Absolute Error / Errore medio assoluto)**: metrica di regressione pari alla media delle differenze assolute tra valori reali e predetti; è espressa nella stessa unità di misura dei dati di output.
- **RMSE (Root Mean Squared Error / Radice dell'errore quadratico medio)**: radice quadrata dell'MSE; riporta l'errore alla scala originale dei dati mantenendo una forte penalizzazione per gli errori grandi.
- **$R^2$ (Coefficiente di determinazione)**: metrica di regressione che misura la proporzione di varianza dei dati spiegata dal modello (tipicamente tra $0$ e $1$, dove $1$ indica predizione perfetta).

## 2. [[2 . Modelli e alberi di decisione]]

- **Apprendimento supervisionato**: paradigma in cui il modello impara una funzione a partire da esempi di training costituiti da coppie input-output etichettate, senza necessità di supervisione continua di un esperto durante l'addestramento.
- **Deep features**: rappresentazioni astratte ricavate automaticamente dai dati o da feature di livello precedente.
- **Entropia ($H(P)$)**: misura matematica dell'incertezza o imprevedibilità di una distribuzione discreta, definita come $H(P) = -\sum_i p_i \log_2 p_i$. Con $n$ esiti varia tra $0$ (probabilità concentrata su un solo esito) e $\log_2 n$ (esiti equiprobabili).
- **Cross-entropy ($H(P, Q)$ / Log-loss media)**: misura di discrepanza tra la distribuzione reale $P$ e quella predetta $Q$: $H(P, Q) = -\sum_i p_i \log_2 q_i = H(P) + D_{\mathrm{KL}}(P \| Q)$. Non è simmetrica ed è minima quando $Q = P$.
- **Albero di decisione**: modello che seleziona feature (discrete o continue) e soglie tramite una procedura euristica ricorsiva *greedy* per suddividere i dati in gruppi. Ha basso costo di predizione ma può andare in overfitting se troppo profondo.
- **Overfitting**: fenomeno per cui un modello si adatta eccessivamente ai dati di training (es. alberi troppo profondi o pesi molto grandi), peggiorando la capacità di generalizzare su nuovi dati.
- **Guadagno d'informazione / Mutua informazione ($I(X; Y)$)**: riduzione dell'entropia ottenuta conoscendo una feature, definita come $I(X; Y) = H(Y) - H(Y \mid X)$, dove $H(Y \mid X)$ è l'**entropia condizionale** (incertezza residua su $Y$ noto $X$). È simmetrica e guida gli split negli alberi e la selezione delle feature.
- **Random forest**: modello *ensemble* che combina molti alberi di decisione costruiti su campioni diversi dei dati (*bagging*) e sottoinsiemi casuali di feature; riduce instabilità e overfitting rispetto a un singolo albero, senza risultare più interpretabile.
- **Ensemble**: approccio che combina più modelli per ottenere predizioni più stabili e accurate rispetto ai singoli componenti.
- **Bagging**: tecnica che addestra più modelli su campioni differenti estratti dal dataset di training.

## 3. [[3 . Naïve Bayes]]

- **Distribuzione congiunta**: distribuzione che assegna una probabilità a ogni combinazione di valori delle variabili; il numero di parametri cresce esponenzialmente con il numero di feature ($2^n - 1$ parametri liberi per classe con $n$ feature booleane).
- **Probabilità condizionata**: probabilità di un evento $A$ dato che si è verificato $B$, pari a $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ per $P(B) > 0$.
- **Regola della catena (probabilità)**: regola di fattorizzazione di una distribuzione congiunta in prodotto di probabilità condizionate, es. $P(X_1, X_2 \mid Y) = P(X_1 \mid X_2, Y) P(X_2 \mid Y)$.
- **Modello generativo**: classificatore che stima la distribuzione delle feature data la classe $P(X \mid Y)$ e la probabilità a priori $P(Y)$, applicando poi il teorema di Bayes per classificare.
- **Naïve Bayes**: classificatore generativo che applica l'assunzione di indipendenza condizionale tra le feature data la classe, riducendo i parametri (es. $Kn + (K - 1)$ per $K$ classi e $n$ feature booleane) e predicendo $\hat{y} = \arg\max_{y_k} \pi_k \prod_{i=1}^n P(X_i = x_i \mid Y = y_k)$.
- **Assunzione di indipendenza condizionale**: ipotesi semplificatrice secondo cui, nota la classe $Y$, le feature sono statisticamente indipendenti tra loro ($P(X_1, \dots, X_n \mid Y) = \prod_{i=1}^n P(X_i \mid Y)$). Anche se non perfettamente soddisfatta, l'algoritmo resta applicabile pur potendo produrre probabilità meno accurate.
- **Probabilità a priori (Prior, $\pi_k = P(Y = y_k)$)**: probabilità di ciascuna classe stimata come frazione degli esempi appartenenti a quella classe nel training set.
- **Probabilità a posteriori ($P(Y \mid X)$)**: probabilità che un esempio appartenga alla classe $Y$ date le feature osservate $X$.
- **Massima verosimiglianza (Maximum Likelihood)**: metodo di stima dei parametri che, nel Naïve Bayes discreto, fornisce le frequenze relative delle classi e delle feature condizionate alla classe.

## 4. [[4. Classificazione di documenti]]

- **Classificazione di documenti**: compito di assegnare una categoria a un testo rappresentandolo tramite le parole del vocabolario e scegliendo la classe che massimizza lo score $\log P(Y = y_k) + \sum_j n_j \log P(w_j \mid Y = y_k)$.
- **Bag-of-words**: rappresentazione di un documento come vettore dei conteggi $n_j$ delle occorrenze delle parole del vocabolario, ignorando l'ordine e la posizione delle parole nel testo.

## 5. [[5. Da prodotti a log]]

- **Trasformazione logaritmica (da prodotti a somme / prevenzione dell'underflow)**: proprietà matematica $\log\left(\prod_{i=1}^n p_i\right) = \sum_{i=1}^n \log(p_i)$. Poiché il logaritmo è strettamente crescente, conserva l'ordinamento dei punteggi (e quindi la classe ottima) garantendo maggiore stabilità numerica ed evitando l'*underflow* causato dal prodotto di molte probabilità piccole.

## 6. [[6. Naïve Bayes Gaussiano]]

- **Naïve Bayes Gaussiano**: variante generativa di Naïve Bayes per feature continue che assume una distribuzione Normale $\mathcal{N}(x_i \mid \mu_{ik}, \sigma_{ik}^2)$ per ciascuna feature data la classe, stimando media e varianza in forma chiusa. Nel caso binario con varianze uguali tra le classi produce una frontiera lineare con forma sigmoidea; con varianze diverse può produrre superfici curve o quadratiche.
- **Densità di probabilità (Gaussiana / Normale)**: funzione $f(x_i \mid Y = y_k) = \frac{1}{\sigma_{ik}\sqrt{2\pi}} \exp\left(-\frac{(x_i - \mu_{ik})^2}{2\sigma_{ik}^2}\right)$ parametrizzata da media $\mu_{ik}$ e varianza $\sigma_{ik}^2$ che descrive la distribuzione di una feature continua (fornisce una densità, non la probabilità puntuale di un singolo valore).
- **Rapporto di verosimiglianza**: rapporto $\frac{P(X = x \mid Y = 1)}{P(X = x \mid Y = 0)}$ tra le verosimiglianze delle due classi in un problema binario.
- **Vero positivo ($TP$), Vero negativo ($TN$), Falso positivo ($FP$), Falso negativo ($FN$)**: conteggi fondamentali delle predizioni corrette ed errate rispetto alla classe positiva e negativa, usati per costruire le metriche di classificazione.
- **Accuratezza (Accuracy)**: quota di predizioni corrette sul totale, $\frac{TP + TN}{TP + TN + FP + FN}$. È adatta alla classificazione discreta ma inadeguata per la regressione continua.
- **Precisione (Precision)**: quota di predizioni positive effettivamente corrette, $\frac{TP}{TP + FP}$.
- **Recall (Richiamo)**: quota di esempi positivi reali correttamente individuati, $\frac{TP}{TP + FN}$.
- **F1-score**: media armonica tra precisione e recall, $F_1 = 2\frac{\text{Precisione} \cdot \text{Recall}}{\text{Precisione} + \text{Recall}}$.

## 7. [[7. Regressione logistica]]

- **Modello discriminativo**: classificatore che apprende direttamente la probabilità a posteriori $P(Y \mid X)$ senza modellare la distribuzione delle feature $P(X \mid Y)$; non consente quindi di generare dati sintetici né di segnalare nativamente anomalie lontane dalla frontiera.
- **Regressione logistica**: classificatore discriminativo binario che modella $P(Y = 1 \mid X = x) = \sigma(w_0 + w^\mathsf{T}x)$. Produce una frontiera lineare ($w_0 + w^\mathsf{T}x = 0$ con soglia $0{,}5$), non ammette soluzione in forma chiusa e si addestra iterativamente minimizzando la cross-entropy / log-loss.
- **Sigmoide (Funzione logistica)**: funzione di attivazione non lineare $\sigma(z) = \frac{1}{1 + e^{-z}}$ che mappa $\mathbb{R}$ in $(0, 1)$, interpretabile come probabilità. Ha derivata $\sigma'(z) = \sigma(z)(1 - \sigma(z))$, simmetrica e massima in $z = 0$ ($\sigma(0) = 0{,}5$, $\sigma'(0) = 0{,}25$), che tende a $0$ per $z \to \pm\infty$.
- **Frontiera di decisione (Iperpiano di separazione)**: superficie (nel caso lineare l'iperpiano $w_0 + w^\mathsf{T}x = 0$) che partiziona lo spazio delle feature nelle regioni associate alle classi.
- **Separabilità lineare**: proprietà di un insieme di dati le cui classi possono essere separate da un iperpiano lineare nello spazio delle feature (non verificata ad esempio in problemi come cerchi concentrici o XOR).
- **Efficienza campionaria**: capacità di un modello di convergere a stime stabili con pochi dati di training (maggiore nei modelli generativi con forti assunzioni come Naïve Bayes rispetto alla regressione logistica).
- **Regolarizzazione ($L_1$, $L_2$)**: inserimento di termini di penalizzazione nella funzione di costo per contenere la grandezza dei pesi e prevenire l'overfitting con feature correlate o dati sparsi.
- **Learning rate ($\eta$)**: iperparametro che stabilisce l'ampiezza del passo di aggiornamento dei parametri durante l'ottimizzazione iterativa (discesa del gradiente o algoritmo del percettrone).
- **Mini-batch**: sottoinsieme di esempi usato per ciascun passo di aggiornamento nell'addestramento iterativo; mini-batch piccoli generano aggiornamenti più frequenti ma più rumorosi.
- **Bilanciamento delle classi**: proporzione tra le diverse classi nel training set, che influenza i pesi appresi e le probabilità predette.
- **Regressione logistica multinomiale**: estensione della regressione logistica a $K > 2$ classi con $n \times K + K$ parametri e attivazione softmax; con più di due classi la classe più probabile può avere probabilità inferiore a $0{,}5$ nelle zone di confine (predizione a bassa confidenza).
- **Bias ($w_0$ o $b$)**: termine costante additivo, indipendente dalle feature d'ingresso, che rappresenta il punteggio a priori quando tutti gli ingressi sono nulli e trasla geometricamente l'iperpiano lontano dall'origine.
- **Softmax**: funzione di attivazione multi-classe $P(Y = k \mid X = x) = \frac{\exp(s_k(x))}{\sum_{j=1}^K \exp(s_j(x))}$ che trasforma punteggi lineari in una distribuzione di probabilità in $(0, 1)$ con somma pari a $1$; generalizza la sigmoide ed è tipicamente associata alla *categorical cross-entropy*.
- **MNIST**: dataset standard composto da immagini in scala di grigi ($28 \times 28$ pixel) raffiguranti cifre manoscritte da $0$ a $9$.

## 8. [[8. Expressiveness]]

- **Percettrone**: modello elementare di neurone artificiale a singolo strato per la classificazione binaria, che calcola la somma pesata con bias $z = \sum_i w_i x_i + b$ seguita da una soglia binaria.
- **Algoritmo del percettrone e teorema di convergenza**: regola di aggiornamento iterativo sui soli errori ($w_i \leftarrow w_i + \eta(y - \hat{y})x_i$, $b \leftarrow b + \eta(y - \hat{y})$). Se il problema è linearmente separabile (come la porta logica NAND), il teorema di convergenza garantisce di trovare una soluzione in un numero finito di passi.
- **Percettrone multistrato (MLP)**: rete neurale composta da più strati di neuroni con attivazioni non lineari, in grado di rappresentare frontiere non lineari superando il limite dell'iperpiano piatto del singolo percettrone.
- **Funzione di attivazione**: trasformazione (tipicamente non lineare) applicata all'input pesato $z = w^\mathsf{T}x + b$ di un neurone; senza attivazioni non lineari la composizione di più strati resterebbe una trasformazione lineare o affine.
- **Soglia binaria (funzione a gradino)**: funzione di attivazione che vale $1$ per $z \ge 0$ e $0$ altrimenti; avendo derivata nulla quasi ovunque, non è adatta a discesa del gradiente e backpropagation.
- **Tangente iperbolica ($\tanh$)**: funzione di attivazione non lineare centrata in zero con uscita in $[-1, 1]$; satura agli estremi dove la derivata tende a zero.
- **ReLU (Rectified Linear Unit)**: funzione di attivazione $\operatorname{ReLU}(z) = \max(0, z)$ che azzera gli input negativi e mantiene invariati quelli positivi. La derivata è $1$ per $z > 0$ (attenuando la scomparsa del gradiente) e $0$ per $z < 0$.

## 9. [[9 - Training]]

- **Forward pass**: attraversamento della rete dall'input all'output in cui ogni livello calcola $z^l = W^l a^{l-1} + b^l$ e $a^l = \sigma(z^l)$ fino alla predizione e alla funzione di errore $E$.
- **Backward pass / Backpropagation**: algoritmo di addestramento che, applicando la regola della catena dall'output verso i primi livelli (equazioni BP1–BP4) e usando le attivazioni salvate nel forward pass, calcola i gradienti dell'errore rispetto a pesi e bias. Non si usa in inferenza.
- **Inferenza**: fase di utilizzo del modello già addestrato per produrre predizioni tramite il solo forward pass, con pesi congelati e senza aggiornamenti.
- **Vettore delta ($\delta^l = \frac{\partial E}{\partial z^l}$)**: vettore delle derivate parziali dell'errore complessivo rispetto agli input pesati del livello $l$; misura la sensibilità della loss rispetto a ciascun neurone e permette di ricavare i gradienti di bias (BP3) e pesi (BP4).
- **Prodotto di Hadamard ($\odot$)**: moltiplicazione elemento per elemento tra vettori o matrici, usata nella backpropagation e nei gate delle LSTM.
- **Saturazione**: condizione in cui un'attivazione come sigmoide o $\tanh$ riceve input molto grandi in modulo e si appiattisce verso i valori limite, portando la derivata quasi a zero.
- **Scomparsa del gradiente (Vanishing gradient)**: riduzione progressiva del segnale di gradiente verso zero nei primi strati di reti profonde, dovuta al prodotto ripetuto di matrici dei pesi e derivate di attivazioni piccole (come nella sigmoide satura, dove $\sigma' \le 0{,}25$).
- **Neuroni morti (Dying ReLU)**: fenomeno per cui i neuroni con attivazione ReLU che ricevono input negativi hanno derivata nulla e non riescono più ad aggiornare i propri pesi.

## 10. [[10. Text and images]]

- **Inductive bias (Bias induttivo)**: assunzione architetturale scelta in base alla struttura del dato (es. struttura spaziale per le immagini, ordine sequenziale per testo e serie temporali).
- **Flattening (Appiattimento)**: trasformazione di una matrice o tensore in un vettore unidimensionale per l'ingresso in strati completamente connessi; conserva i valori ma perde la località e la struttura topologica/spaziale.
- **CNN (Convolutional Neural Network / Rete neurale convoluzionale)**: rete neurale che applica piccoli kernel condivisi su regioni locali per riconoscere pattern in posizioni diverse con un numero ridotto di parametri.
- **Località spaziale**: assunzione induttiva secondo cui pixel o informazioni vicine in un'immagine tendono a essere correlati.
- **Kernel (Filtro)**: matrice di pesi che definisce un pattern locale e viene fatta scorrere lungo l'input per rilevarne la presenza.
- **Feature map**: mappa prodotta da un kernel convoluzionale che evidenzia le posizioni dell'input con maggiore corrispondenza al pattern; $N$ kernel generano $N$ canali ($H' \times W' \times N$).
- **Vision Transformer (ViT)**: architettura basata su Transformer che suddivide l'immagine in **patch**, le rappresenta come token e usa una codifica posizionale per applicare l'attenzione.
- **Token**: unità discreta elementare (carattere, parola o patch d'immagine) che compone una sequenza in ingresso o in uscita.
- **Problemi sulle sequenze (`sequence-to-result`, `sequence-to-sequence`, `result-to-sequence`, predizione del termine successivo)**: principali compiti su dati sequenziali — produrre un singolo output da una sequenza (es. classificazione di testo), trasformare una sequenza in un'altra (es. traduzione, speech recognition), generare una sequenza da un input non sequenziale (es. image captioning), o predire l'elemento successivo di una sequenza.
- **RNN (Recurrent Neural Network / Rete neurale ricorrente)**: rete con connessioni di feedback scandite da passi temporali discreti (rappresentabile in forma compatta con ciclo o *unfolded* / srotolata) che elabora una sequenza un elemento alla volta mantenendo uno stato nascosto.
- **Transformer**: architettura basata principalmente sull'attenzione capace di elaborare in parallelo gli elementi della sequenza, utilizzando codifiche posizionali per preservarne l'ordine.
- **Transformer block**: blocco modulare che alterna un livello di self-attention (scambio di informazioni tra token) e un livello feed-forward applicato indipendentemente a ciascun token.

## 11. [[11. Convoluzioni]]

- **Convoluzione (e convoluzione $1 \times 1$)**: operazione che fa scorrere un kernel come finestra scorrevole (*sliding window*) sull'input per produrre una feature map. Una convoluzione con kernel $1 \times 1$ realizza una **compressione lineare** riducendo il numero di canali senza alterare la struttura spaziale.
- **Padding (`valid`, `same`, `zero-padding`)**: aggiunta artificiale di valori (es. zeri o replica dei pixel adiacenti) ai bordi dell'input per applicare il filtro anche alle estremità e controllare la dimensione d'uscita. `Valid` non aggiunge padding (riduce l'output); `same` preserva le dimensioni spaziali con stride unitario.
- **Stride**: passo di scorrimento del filtro convoluzionale o della finestra di pooling; stride maggiori di $1$ riducono la sovrapposizione dei campi recettivi e sotto-campionano l'output.
- **Profondità (di un layer convoluzionale)**: numero di filtri distinti ($C_{\text{out}}$) del layer, pari al numero di canali (feature map) in uscita.
- **Campo recettivo**: porzione locale dell'input osservata e aggregata da un filtro convoluzionale, da un'unità di pooling o da un neurone.
- **Filtro a derivata finita (Rilevamento dei bordi)**: kernel come $[-1 \quad 1]$ o $[-1 \quad 0 \quad 1]$ usato per individuare gradienti locali e discontinuità di intensità orizzontali o verticali.
- **Pooling e Max pooling**: operazione deterministica senza parametri addestrabili che aggrega i valori in ciascun campo recettivo (estraendo il massimo nel *max pooling*, o la media come in `GlobalAveragePooling2D`), riducendo dimensioni spaziali e computazione e introducendo invarianza locale alle traslazioni.
- **Residual learning e Skip connection (Residual shortcut connection)**: formulazione in cui gli strati intermedi apprendono la funzione residua $\mathcal{F}(x) = \mathcal{H}(x) - x$ e sommano l'input originale all'uscita ($\mathcal{H}(x) = \mathcal{F}(x) + x$). La scorciatoia crea un percorso diretto per il gradiente durante la backpropagation, mitigando il vanishing gradient nelle reti profonde.
- **Modello Encoder-Decoder**: architettura composta da un **encoder** che converte l'input in una rappresentazione interna ad alto livello e da un **decoder** che genera l'output desiderato a partire da tale rappresentazione (es. *image captioning*).
- **Strato denso (`Dense` / Fully connected)**: livello in cui ogni neurone è collegato a tutti i valori del vettore di ingresso tramite propri pesi e bias, sintetizzando combinazioni di feature o calcolando i punteggi delle classi finali.
- **Dropout (e Inverted dropout)**: regolarizzazione che in training azzera casualmente le uscite dei neuroni con probabilità $p$ (*dropout rate*) per migliorare la generalizzazione. Con l'*inverted dropout* le uscite attive sono scalate di $\frac{1}{1 - p}$ in training, lasciandole invariate in inferenza quando tutti i neuroni sono attivi.
- **BatchNormalization**: strato che normalizza le attivazioni; in inferenza impiega le statistiche medie apprese durante l'addestramento anziché ricalcolarle sul singolo dato.

## 12. [[12. LSTM]]

- **Approccio memoryless**: schema privo di memoria ricorrente che calcola l'uscita all'istante $t$ osservando solo una finestra fissa di ingressi recenti; inadatto a gestire dipendenze temporali lunghe.
- **LSTM (Long Short-Term Memory)**: architettura ricorrente dotata di una cella di memoria $C_t$ (C-line) e di porte (*gate*) che controllano come e quando conservare, aggiornare o esporre le informazioni, gestendo efficacemente le dipendenze lunghe.
- **Forget gate ($f_t$)**: porta della LSTM ($f_t = \sigma(W_f \cdot [h_{t-1}, x_t] + b_f)$) che produce una maschera in $(0, 1)$ per decidere quali componenti della memoria precedente $C_{t-1}$ conservare o scartare.
- **Update gate / Input gate ($i_t$) e valori candidati ($\tilde{C}_t$)**: blocco della LSTM in cui l'*input gate* ($i_t = \sigma(W_i \cdot [h_{t-1}, x_t] + b_i)$) filtra i nuovi valori candidati $\tilde{C}_t = \tanh(W_C \cdot [h_{t-1}, x_t] + b_C)$ per aggiornare lo stato secondo $C_t = f_t * C_{t-1} + i_t * \tilde{C}_t$.
- **Output gate ($o_t$)**: porta della LSTM ($o_t = \sigma(W_o \cdot [h_{t-1}, x_t] + b_o)$) che seleziona quali parti dello stato aggiornato (rinormalizzato con $\tanh$) esporre sull'uscita $h_t = o_t * \tanh(C_t)$.

## 13. [[13. Attention]]

- **Attention (Meccanismo di attenzione)**: meccanismo che consente a un modello di concentrarsi dinamicamente su parti diverse dell'input in base al compito, spesso realizzato tramite *gating map* generate da una rete. Lo strato di attenzione puro ha $0$ parametri addestrabili, è deterministico, differenziabile e privo di stato di memoria interno.
- **Approccio key-value (Query, Key, Value, Score e Pesi di attenzione)**: memoria associativa in cui si confronta una **query** $q$ con le **chiavi** $k_i$ calcolando gli **score** $a_i = \alpha(q, k_i)$ (via *dot product* o MLP), li si normalizza tramite softmax nei **pesi di attenzione** $\vec{b}$ e si restituisce la somma pesata dei **valori** $o = \sum_{i=1}^n b_i v_i$.
- **Self-attention**: variante dell'attenzione in cui ogni token della sequenza interagisce direttamente anche con token lontani e i valori fungono anche da chiavi, senza una lista separata di chiavi.
- **Invarianza alle permutazioni**: proprietà dell'attenzione pura per cui la somma pesata dipende solo dal contenuto dei vettori e non dal loro indice, vedendo la sequenza come un insieme non ordinato.
- **Positional embedding (Codifica posizionale)**: rappresentazione associata a ciascun token (o patch) nei Transformer per codificarne la posizione nella sequenza, superando l'invarianza alle permutazioni dell'attenzione.
- **Maschera causale**: maschera fissa applicata nei compiti autoregressivi per oscurare i token futuri, consentendo a ciascun token di accedere soltanto ai token passati e al presente.
- **Dilated CNN**: architettura convoluzionale per sequenze che impiega kernel intervallati da zeri per ampliare il campo recettivo senza aumentare il numero di parametri, particolarmente efficace su più strati in cascata.
- **Multi-head attention**: estensione che affianca più **teste** di attenzione in parallelo: ogni testa proietta linearmente query, chiavi e valori in sottospazi dedicati per focalizzarsi simultaneamente su posizioni e relazioni diverse; gli output vengono infine concatenati lungo le feature e riproiettati con uno strato lineare.
