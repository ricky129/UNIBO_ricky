# Modello e decisione
La regressione logistica è un classificatore **discriminativo**: modella direttamente la probabilità a posteriori $P(Y\mid X)$, senza stimare le distribuzioni $P(X\mid Y)$ delle feature per classe come fa [[3 - Naïve Bayes|Naïve Bayes]].

Nel caso binario ($Y \in \{0, 1\}$), data la combinazione lineare $z$ delle feature $x$ con i rispettivi pesi $w$ e il termine di bias $w_0$:

$$
P(Y=1\mid X=x)
=\sigma(w_0+w^\mathsf{T}x),
\qquad
\sigma(z)=\frac{1}{1+e^{-z}}
$$

> [!NOTE] Sigmoide o funzione logistica
> La **sigmoide** $\sigma(z)$ è una funzione non lineare continua che mappa qualsiasi valore reale $z \in (-\infty, +\infty)$ nell'intervallo aperto $(0,1)$, interpretandone il risultato come probabilità.
>
> La sua derivata prima è simmetrica, tende a 0 per $z \to \pm\infty$ ed è massima in $z=0$, dove $\sigma(0)=0{,}5$ e $\sigma'(0)=0{,}25$.

Con soglia di decisione fissata a $0{,}5$, la frontiera di separazione è l'iperpiano definito da:

$$
w_0+w^\mathsf{T}x=0
$$

Allontanandosi dall'iperpiano verso una classe, la probabilità predetta cresce rapidamente verso 1 (o decresce verso 0).

A parità di varianze tra le classi, anche Naïve Bayes Gaussiano produce una probabilità a posteriori che ha la stessa forma logistica: vedi il confronto in [[6 - Naïve Bayes Gaussiano#Caso binario con varianze uguali|Naïve Bayes Gaussiano]].

# Limitazioni

## Assunzione di linearità e separabilità
Il modello assume che le classi siano separabili tramite un iperpiano lineare nello spazio delle feature. Se la frontiera reale è marcatamente non lineare (ad esempio cerchi concentrici o problema dello XOR), la regressione logistica standard fallisce. Inoltre, il modello lineare entra in difficoltà quando la decisione richiede un confronto diretto tra le feature, come i problemi di [[4 - Classificazione di documenti]], in cui la regola di decisione non dipende dal valore assoluto delle singole variabili prese isolatamente, ma dalla **relazione/confronto tra i valori di due o più feature** (ad esempio: condizionare la decisione a regole del tipo $x_1 > x_2$, oppure $x_2 == x_3$, o un'uguaglianza/disuguaglianza booleana tipo XOR).

## Assenza di soluzione in forma chiusa
A differenza di [[3 - Naïve Bayes|Naïve Bayes]] o della [[1 - Regressione lineare|regressione lineare]], per la regressione logistica non esiste una formula analitica esplicita per calcolare i parametri ottimali. L'addestramento richiede algoritmi iterativi basati su discesa del gradiente.

## Efficienza campionaria
Grazie all'assunzione di indipendenza condizionale, [[3 - Naïve Bayes#Assunzione di indipendenza condizionale|Naïve Bayes]] converge con un numero ridotto di esempi di training. La regressione logistica fa meno assunzioni a priori, ma richiede generalmente un campione di dati più ampio per trovare pesi stabili ed evitare forti oscillazioni.

## Rilevamento di anomalie e generazione dati
Modellando direttamente la frontiera discriminativa $P(Y\mid X)$ anziché la distribuzione dei dati $P(X\mid Y)$:
- **Rilevamento di anomalie**: un esempio anomalo ma posizionato lontano dalla frontiera sul lato positivo riceverà comunque una probabilità vicina a 1 con alta confidenza; il modello non ha modo di segnalare che l'esempio è atipico rispetto alla distribuzione di input.
- **Nessuna generazione di dati**: non conoscendo $P(X\mid Y)$, non è possibile campionare dati sintetici.

## Rischio di over-fitting
Con feature correlate o dati sparsi i pesi possono assumere valori molto grandi; si ricorre a termini di regolarizzazione ($L_1$ o $L_2$) per mantenere i coefficienti vicini a zero.

# Addestramento
L'algoritmo stima i pesi massimizzando la verosimiglianza delle etichette (o minimizzando la [[2 - Modelli e alberi di decisione#Entropia e cross-entropy|cross-entropy]] / log-loss) tramite metodi iterativi come la discesa del gradiente:
- Il risultato può dipendere dall'inizializzazione dei pesi e dal learning rate (non garantisce necessariamente la convergenza al minimo globale in contesti complessi).
- Con mini-batch piccoli gli aggiornamenti sono più frequenti ma più rumorosi.
- Il bilanciamento delle classi nel training set influenza i pesi appresi e le probabilità predette.

> [!NOTE] Soluzioni in forma chiusa a confronto
> - **Naïve Bayes**: **Sì**, stima frequenze, medie e varianze analiticamente in un unico passaggio sui dati.
> - **Regressione Lineare**: **Sì**, i pesi si ottengono analiticamente tramite l'[[1 - Regressione lineare#Soluzione e addestramento|equazione normale]] dei minimi quadrati.
> - **Regressione Logistica**: **No**, richiede discesa del gradiente.
> - **Alberi di Decisione**: **No**, impiegano una procedura euristica ricorsiva greedy ([[2 - Modelli e alberi di decisione#Alberi di decisione|alberi di decisione]]).

# Confronto con modelli generativi

| Proprietà            | Generativo: [[3 - Naïve Bayes]]                                                             | Discriminativo: Regressione logistica                       |
| :------------------- | :-------------------------------------------------------------------------------------- | :---------------------------------------------------------- |
| **Cosa apprende**    | Distribuzione congiunta modellando $P(X\mid Y)$ e $P(Y)$; ricava $P(Y\mid X)$ con Bayes | Modella direttamente la frontiera $P(Y\mid X)$              |
| **Addestramento**    | Conteggi e stime di parametri (forma chiusa)                                            | Ottimizzazione iterativa dei pesi (discesa del gradiente)   |
| **Campioni ridotti** | Più rapido a convergere con pochi dati                                                  | Richiede tipicamente più dati per stimare parametri stabili |

# Più di due classi: regressione multinomiale

La **regressione logistica multinomiale** estende il modello a $K > 2$ classi:
- Con $n$ feature di input e $K$ classi, il numero totale di parametri è $n \times K + K$ (matrice di pesi di ordine $n \times K$ più $K$ termini di bias, con complessità $\mathcal{O}(n \cdot K)$).

> [!NOTE] Bias ($w_0$ oppure $b$) — Legato al Modello / alla Classe
> - **Che cos'è**: È un termine costante additivo che non dipende da alcuna feature d'ingresso.
> - **Cosa fa**: Rappresenta il punteggio di base (a priori) quando tutti gli attributi $x_i$ sono pari a zero.
> - **Additivo**: Non viene moltiplicato per le feature. Geometricamente trasla l'iperpiano di separazione lontano dall'origine, mentre probabilisticamente riflette quanto una classe sia favorita a prescindere dai dati specifici.

- Ogni feature ha un peso valutato specificamente per ciascuna classe; i pesi possono essere sia positivi sia negativi e riflettono l'influenza della feature per quella classe.
- Per un generico input $X$ non è affatto garantito che la classe $Y$ del caso più probabile non abbia probabilità $>0{,}5$, questo indica che l'input si trova in una **zona di confine** tra più classi. Il modello esprime una predizione con **bassa confidenza**:
	- **Nel caso binario (2 classi)**: Se $P(Y=1 \mid X) = 0{,}30$, allora la probabilità della classe opposta è automaticamente $P(Y=0 \mid X) = 0{,}70$. In 2 sole classi, la classe vincente ha **sempre** una probabilità superiore o uguale a $0{,}5$ (maggioranza assoluta);
	- **Nel caso multinomiale (**$m > 2$ **classi)**: La funzione Softmax distribuisce la probabilità totale ($1{,}0$, cioè $100\%$) tra tutte le $m$ classi disponibili. Di conseguenza, **la probabilità vincente può essere molto inferiore a** $0{,}5$.

I punteggi lineari $s_k(x) = w_{0k} + w_k^\mathsf{T}x$ vengono trasformati in probabilità mediante la **funzione softmax**:

$$
P(Y=k\mid X=x)
=\frac{\exp(s_k(x))}{\sum_{j=1}^{K}\exp(s_j(x))}
$$

Caratteristiche fondamentali della **softmax**:
- Generalizza la sigmoide al caso multi-classe producendo valori strettamente nell'intervallo $(0, 1)$.
- Per ogni singolo esempio di input, la somma delle probabilità predette su tutte le classi è pari a 1.
- Nel caso con 2 sole classi coincide con la sigmoide della regressione logistica binaria.
- È la funzione di attivazione di output tipicamente impiegata nelle reti neurali multi-classe associata alla loss di *categorical cross-entropy* (vedi [[2 - Modelli e alberi di decisione#Entropia e cross-entropy|cross-entropy]]).
# Recap degli appunti finora
## Regressione lineare
Predice un valore continuo con una **combinazione lineare delle feature**, $\hat y=w_0+w^\mathsf{T}x$: il modello calcola una stima numerica sommando i valori di ciascuna caratteristica moltiplicati per i rispettivi pesi e aggiungendo un termine di sfasamento iniziale. Si addestra minimizzando l’**errore quadratico medio**; i pesi si possono calcolare in **forma chiusa** con l’equazione normale, oppure con **metodi iterativi** su problemi grandi.
## Apprendimento supervisionato, entropia e alberi
Il modello impara da esempi con input e output attesi. Gli alberi dividono i dati usando feature e soglie; **Guadagno informativo**: $H(Y)-H(Y\mid X)$, in cui $H(Y)$ è l'**entropia**, ovvero una misura matematica dell'incertezza o del grado di imprevedibilità di una variabile casuale $X$; e $H(Y|X)$ è l'**entropia condizionale**, che quantifica l'incertezza residua della variabile $Y$ quando si conosce già il valore di $X$. Misura quanto uno split riduce l’incertezza. Alberi profondi possono fare over-fitting; le random forest combinano alberi per ridurne l’instabilità. L’entropia è massima con esiti equiprobabili; la **cross-entropy** misura quanto una distribuzione predetta si discosta da quella reale ed è minima quando coincidono.
## Naïve Bayes
È un classificatore generativo: stima $P(Y)$ e $P(X_i\mid Y)$ dai dati etichettati, assumendo **indipendenza condizionale** tra le feature data la classe, ovvero che le due feature possono anche essere correlate tra loro in generale, ma diventano statisticamente indipendenti nel momento in cui si conosce il valore della classe di appartenenza. Per classificare sceglie la classe col **punteggio $P(Y)\prod_i P(X_i\mid Y)$ più alto**. L’indipendenza è un’ipotesi semplificatrice: se non è perfetta il modello si può comunque applicare, anche se le probabilità possono essere meno accurate.
## Classificazione di documenti
Nel modello bag of words, il documento è rappresentato come un vettore di conteggi delle occorrenze delle parole. Per classificare un nuovo documento in una certa classe si calcola per ciascuna classe un **punteggio dato dalla probabilità a priori della classe** stessa sommata ai **contributi di ogni parola** presente nel testo, ottenuti moltiplicando la frequenza della parola per il logaritmo della sua probabilità condizionata alla classe, e infine si assegna la categoria che ottiene il valore complessivo più alto.
## Dai prodotti alle somme
Per proprietà aritmetica si possono trasformare produttorie in sommatorie usando i logaritmi e, essendo crescente, conserva l’ordine dei punteggi. In Naïve Bayes semplifica i calcoli e riduce l’underflow; è una proprietà matematica generale, mentre in un contesto generale senza questa ipotesi la scomposizione richiederebbe di considerare le reciproche dipendenze tra le variabili con probabilità condizionate incrociate.
## Naïve Bayes Gaussiano
Quando una caratteristica assume valori numerici continui, **il modello ipotizza che i suoi valori seguano una distribuzione statistica normale**, cioè la classica curva a campana. Questa curva cambia in base alla classe a cui appartiene l'oggetto: **il modello calcola quindi una media e una varianza distinte per ciascuna categoria**, descrivendo così con quale probabilità si osserva un determinato valore numerico all'interno di quella specifica classe. Durante l’addestramento stima media e varianza. Le metriche di classificazione incluse negli appunti sono **accuratezza, precisione, recall e F1**. Nel caso binario con varianze uguali, i termini quadratici si cancellano e il log-rapporto diventa lineare.
## Regressione logistica
È discriminativa: **modella direttamente $P(Y\mid X)$ tramite la sigmoide applicata a una combinazione lineare**. La frontiera binaria è un **iperpiano**; i pesi si apprendono in genere con **ottimizzazione iterativa, minimizzando la log-loss**. Con varianze uguali, Naïve Bayes Gaussiano può avere la stessa forma probabilistica, ma i due modelli apprendono in modo diverso. Per più classi si usa la **softmax**.

Filo conduttore: alberi e classificatori lineari definiscono regole di decisione; Naïve Bayes costruisce la decisione dalle distribuzioni delle feature e delle classi, mentre la regressione logistica apprende direttamente la probabilità della classe. Il PDF precedente termina con la classificazione multinomiale/MNIST; i nuovi lucidi aprono il tema del deep learning e poi delle reti neurali.
