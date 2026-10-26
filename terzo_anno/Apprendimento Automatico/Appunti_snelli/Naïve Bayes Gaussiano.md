## Feature continue
Per una feature continua si usa una densità di probabilità. Naïve Bayes Gaussiano assume che, data la classe, ciascuna feature abbia una distribuzione Normale:

$$
f(x_i\mid Y=y_k)
=\mathcal{N}(x_i\mid\mu_{ik},\sigma_{ik}^2)
=\frac{1}{\sigma_{ik}\sqrt{2\pi}}
\exp\left(-\frac{(x_i-\mu_{ik})^2}{2\sigma_{ik}^2}\right)
$$


> [!NOTE] La funzione $\text{exp}$
> La funzione esponenziale $\exp(z)=e^z$ trasforma qualsiasi numero reale $z \in (-\infty, +\infty)$, nel nostro caso la combinazione lineare delle feature $z = w_0 + w^\mathsf{T}x$, in un valore **positivo** $\in$ $(0, +\infty)$. è uno **strumento algebrico intermedio** per eliminare i numeri negativi e preparare i punteggi alla normalizzazione che verrà fatta dalla sigmoide.

$\mu_{ik}$ e $\sigma_{ik}^2$ sono la media e la varianza della feature $X_i$ tra gli esempi della classe $y_k$. La formula dà una densità, non la probabilità di un singolo valore. Durante il training media e varianza si stimano separatamente per ogni feature e classe, in forma chiusa. Per la probabilità congiunta si assume **indipendenza condizionale**, come nel [[Appunti_snelli/Naïve Bayes#Assunzione di indipendenza condizionale|Naïve Bayes discreto]].

## Caso binario con varianze uguali
Nel caso binario, se per ogni feature la varianza è uguale nelle due classi, i termini quadratici delle densità Gaussiane si cancellano quando si confrontano le probabilità posteriori. Il log-rapporto diventa lineare nelle feature e la frontiera di decisione è un iperpiano.
Se le varianze differiscono tra le classi, i termini quadratici in generale restano e la frontiera può essere curva.

# Metriche di valutazione della classificazione
Per una classe positiva, $TP$ sono i veri positivi, $TN$ i veri negativi, $FP$ i falsi positivi e $FN$ i falsi negativi.

- **Accuratezza**: quota di predizioni corrette.

  $$
  \frac{TP+TN}{TP+TN+FP+FN}
  $$

- **Precisione**: quota di predizioni positive che sono corrette.

  $$
  \text{Precisione}=\frac{TP}{TP+FP}
  $$

- **Recall o richiamo**: quota di esempi positivi reali individuati.

  $$
  \text{Recall}=\frac{TP}{TP+FN}
  $$

  Dalla recall e dal numero di positivi si possono ricavare i falsi negativi. Precisione e quota di positivi, da sole, non bastano sempre a determinare i falsi positivi.

- **F1-score**: media armonica tra precisione e recall.

  $$
  F_1=2\frac{\text{Precisione}\cdot\text{Recall}}
  {\text{Precisione}+\text{Recall}}
  $$

# Regressione logistica

## Modello e decisione
La regressione logistica è **discriminativa**: modella direttamente $P(Y\mid X)$, senza stimare le distribuzioni delle feature per classe. Nel caso binario, data la combinazione lineare $z$ delle feature $X_i$ e i loro relativi pesi $w_i$ la quale misura quanto il dato "pende" verso la classe 1 in termini di punteggio:

$$
P(Y=1\mid X=x)
=\sigma(w_0+w^\mathsf{T}x),
\qquad
\sigma(z)=\frac{1}{1+e^{-z}}
$$

Il che dimostra che anziché sprecare tempo a modellare la forma e la distribuzione dei dati di ciascuna classe (cioè $P(X \mid Y)$ come fa Naïve Bayes), la Regressione Logistica punta **direttamente all'obiettivo finale**: calcolare la probabilità $P(Y=1 \mid X)$ che l'istanza appartenga alla classe 1.

> [!NOTE] Sigmoide
> La **sigmoide** $\sigma(z)$, detta anche **funzione logistica**, è una funzione non lineare con una caratteristica curva a forma di S.
>
> **A cosa serve?** La combinazione lineare $z=w_0+w^\mathsf{T}x$ può assumere qualsiasi valore reale, mentre una probabilità deve essere compresa tra 0 e 1. La sigmoide trasforma il punteggio $z$ in un valore nell'intervallo aperto $(0,1)$.
>
> La derivata $\sigma'(z)=\sigma(z)(1-\sigma(z))$ descrive quanto rapidamente varia la probabilità predetta al variare di $z$. È massima in $z=0$, dove $\sigma(0)=0{,}5$:
>
> $$
> \sigma'(0)=0{,}5(1-0{,}5)=0{,}25
> $$
>
> In questo punto la curva è più ripida. Per $z\to\pm\infty$, invece, la sigmoide si appiattisce e la derivata tende a zero.
Con soglia $0{,}5$, la frontiera di decisione è il piano definito da $w_0+w^\mathsf{T}x=0$. La probabilità assegnata alla classe 1 cresce muovendosi verso la frontiera e tende a 0 o 1 allontanandosi dalla frontiera verso una delle due classi.

Il confronto con Naïve Bayes Gaussiano: con varianze uguali tra le classi, Naïve Bayes produce una probabilità della stessa forma logistica. La dimostrazione è in [[Appunti_snelli/Naïve Bayes Gaussiano#Caso binario con varianze uguali|questa sezione]]. I procedimenti di training restano diversi.

## Addestramento
La regressione logistica apprende i pesi dai dati massimizzando la verosimiglianza delle etichette, o minimizzando la log-loss. In genere non esiste una soluzione chiusa: si usano metodi iterativi come la discesa del gradiente. L'algoritmo non stima medie e varianze delle feature come Naïve Bayes Gaussiano.

- Il risultato della discesa del gradiente può dipendere dall'inizializzazione e dal learning rate; il metodo non garantisce sempre il minimo globale.
- Nei mini-batch più piccoli si aggiornano i pesi più spesso, ma gli aggiornamenti sono più rumorosi.
- Le proporzioni delle classi nel training possono influenzare i pesi e le probabilità predette.

> [!NOTE] I modelli studiati precedentemente hanno una soluzione in forma chiusa?
> - **Naïve Bayes (Discreto e Gaussiano)**: **SÌ, ha una soluzione in forma chiusa**. I parametri (probabilità a priori, medie e varianze) si calcolano direttamente con un unico passaggio sui dati d'addestramento tramite semplici formule analitiche di conteggio e media/varianza (Stima di Massima Verosimiglianza - MLE).
> - **Regressione Lineare**: **SÌ, ha una soluzione in forma chiusa**. Esiste una formula analitica esplicita per trovare i pesi ottimali (l'equazione normale delle matrici), anche se per dataset enormi si può usare la discesa del gradiente.
> - **Alberi di Decisione (Decision Trees)**: **NO, non hanno una soluzione in forma chiusa**, ma non usano nemmeno la discesa del gradiente. Si addestrano tramite un **algoritmo euristico ricorsivo (greedy)** che sceglie passo-passo la suddivisione.


## Modelli generativi e discriminativi

|               | Generativo: Naïve Bayes                               | Discriminativo: regressione logistica                  |
| ------------- | ----------------------------------------------------- | ------------------------------------------------------ |
| Cosa apprende | $P(X\mid Y)$ e $P(Y)$; ricava $P(Y\mid X)$ con Bayes. | Modella direttamente $P(Y\mid X)$ e la frontiera.      |
| Training      | Stima frequenze o parametri delle distribuzioni.      | Ottimizza i pesi, in genere con discesa del gradiente. |

## Più di due classi

La **regressione logistica multinomiale** estende la regressione logistica a $K$ classi:
- Con $n$ feature in input e $K$ classi, il numero totale di parametri è $n \times K + K$ (cioè una matrice di pesi $n \times K$ più $K$ termini di bias, crescendo come $\mathcal{O}(n \cdot K)$).
- Il vettore di punteggi lineari $s_k(x) = w_{0k} + w_k^\mathsf{T}x$ valuta ogni feature con un peso tipicamente distinto per ciascuna classe; i pesi indicano l'importanza della feature per la specifica classe e possono assumere valori sia positivi sia negativi.
- Per un dato input non è garantito che esista una classe con probabilità $>0{,}5$ (ad esempio, con molte classi le probabilità possono distribuirsi uniformemente).

Per convertire i punteggi $s_k(x)$ in probabilità si usa la **funzione softmax**:

$$
P(Y=k\mid X=x)
=\frac{\exp(s_k(x))}{\sum_{j=1}^{K}\exp(s_j(x))}
$$

La funzione softmax:
- Generalizza la sigmoide logistica al caso multiclasse (restituendo probabilità nell'intervallo aperto $(0,1)$, mai negative o superiori a 1).
- Per ogni singolo esempio di input, la somma delle probabilità predette su tutte le classi è esattamente 1 (mentre non è la somma su un minibatch a fare 1).
- Può essere usata anche nel caso binario ($K=2$), dove coincide con la formulazione logistica standard.
- Nelle reti neurali per classificazione multiclasse è l'attivazione finale tipicamente associata alla loss di *categorical crossentropy*.

Come nel caso binario, i parametri non si ricavano in generale in forma chiusa ma si ottimizzano con la discesa del gradiente.
