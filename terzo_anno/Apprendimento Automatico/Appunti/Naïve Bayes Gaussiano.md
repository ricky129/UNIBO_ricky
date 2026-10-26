# Naïve Bayes Gaussiano

## Varianti di Naïve Bayes

La variante del classificatore dipende dal tipo di feature e dal modello usato per descriverne la distribuzione condizionata alla classe:

| Modello | Tipo di feature $X_i$ | Modello per $P(X_i \mid Y)$ |
|---|---|---|
| **Naïve Bayes discreto** | Discrete o booleane, per esempio presenza di parole o pixel con valori $0/1$. | Conteggi e frequenze relative. |
| **Naïve Bayes Gaussiano** | Continue, per esempio altezze, temperature e valori reali. | Densità Gaussiana, stimando media $\mu$ e varianza $\sigma^2$ per classe. |

## Feature continue

Per una feature continua, la probabilità di osservare esattamente un singolo valore è zero. Si usa quindi una **densità di probabilità**. Nel classificatore Naïve Bayes Gaussiano si assume che, fissata la classe, ogni feature continua abbia una distribuzione Gaussiana:

$$
f(x_i \mid Y = y_k)
= \mathcal{N}(x_i \mid \mu_{ik}, \sigma_{ik}^{2})
= \frac{1}{\sigma_{ik}\sqrt{2\pi}}
\exp\left(
-\frac{(x_i-\mu_{ik})^2}{2\sigma_{ik}^{2}}
\right)
$$

Qui $\mu_{ik}$ e $\sigma_{ik}^{2}$ sono rispettivamente la media e la varianza della feature $X_i$ tra gli esempi della classe $y_k$. La formula restituisce una densità, non la probabilità del singolo valore. La probabilità che la feature cada in un intervallo si ottiene integrando la densità su quell'intervallo.

Come nel [[Naïve Bayes#Assunzione di indipendenza condizionale|Naïve Bayes discreto]], si assume inoltre che le feature siano indipendenti condizionatamente alla classe. La densità congiunta delle feature è quindi il prodotto delle densità delle singole feature; il classificatore combina questo prodotto con la probabilità a priori della classe per assegnare l'etichetta.

### Esempio: classificazione in base all'altezza

Si può classificare il genere, indicato con $m$ o $f$, usando come feature l'altezza. Il modello stima una distribuzione dell'altezza per ciascuna classe.

![[Pasted image 20261020152237.png]]

Il punto in cui le due distribuzioni si incrociano determina la zona di passaggio tra le classi. La posizione della frontiera dipende dalle distribuzioni stimate e dalle probabilità a priori delle classi.

## Stima dei parametri

Durante l'addestramento, per ogni coppia feature-classe $(i,k)$ si stimano i parametri della Gaussiana. La stima di massima verosimiglianza della media è la media campionaria dei valori di $X_i$ appartenenti alla classe $y_k$:

$$
\hat{\mu}_{ik}
= \frac{1}{N_k}
\sum_{m:\,y^{(m)}=y_k} x_i^{(m)}
$$

La stima di massima verosimiglianza della varianza è:

$$
\hat{\sigma}_{ik}^{2}
= \frac{1}{N_k}
\sum_{m:\,y^{(m)}=y_k}
\left(x_i^{(m)}-\hat{\mu}_{ik}\right)^2
$$

Qui $N_k$ è il numero di esempi di training appartenenti alla classe $y_k$. Si usano i valori della feature relativi a quella classe; la varianza di massima verosimiglianza divide per $N_k$.

## Caso binario con varianze uguali

Consideriamo Naïve Bayes Gaussiano con due classi, $Y\in\{0,1\}$. Per ogni feature $X_i$, supponiamo che la distribuzione condizionata alla classe sia Gaussiana e che la varianza sia uguale nelle due classi:

$$
\sigma_{i0}^{2}=\sigma_{i1}^{2}=\sigma_i^{2}
$$

Applicando il teorema di Bayes e l'[[Naïve Bayes#Assunzione di indipendenza condizionale|ipotesi di indipendenza condizionale]], si confrontano le probabilità posteriori delle classi. Nel log-rapporto, i termini quadratici delle densità Gaussiane si cancellano perché le varianze sono uguali. Il log-rapporto diventa quindi lineare nelle feature:

$$
\log\frac{P(Y=0\mid X=x)}{P(Y=1\mid X=x)}
= b + \sum_{i=1}^{n} a_i x_i
$$

I coefficienti $a_i$ e $b$ dipendono dai parametri stimati dal modello. Non è necessario ricavarne le formule esplicite per capire il risultato: è l'uguaglianza delle varianze tra le classi che elimina i termini quadratici.

Se una feature avesse varianze diverse tra le classi, i termini quadratici in generale non si cancellerebbero. Il log-rapporto conterrebbe allora termini quadratici e la frontiera di decisione potrebbe essere curva. Questo risultato di Naïve Bayes Gaussiano spiega il legame con la regressione logistica, introdotta più avanti.

# Metriche di valutazione della classificazione

Le metriche seguenti valutano le predizioni di un classificatore confrontandole con le etichette corrette. Per una classe considerata positiva, $TP$ è il numero di veri positivi, $TN$ quello dei veri negativi, $FP$ quello dei falsi positivi e $FN$ quello dei falsi negativi.

- **Accuratezza**: frazione di tutte le istanze classificate correttamente.

  $$
  \text{Accuratezza}
  = \frac{TP + TN}{TP + TN + FP + FN}
  $$

  Può essere fuorviante quando le classi sono sbilanciate: un classificatore può ottenere un'accuratezza alta predicendo quasi sempre la classe più frequente.

- **Precisione**: frazione delle predizioni positive che sono corrette.

  $$
  \text{Precisione}
  = \frac{TP}{TP + FP}
  $$

- **Richiamo**: frazione degli esempi positivi reali che il classificatore individua.

  $$
  \text{Richiamo}
  = \frac{TP}{TP + FN}
  $$

- **F1-score**: media armonica tra precisione e richiamo.

  $$
  F_1
  = 2\frac{\text{Precisione}\cdot\text{Richiamo}}
  {\text{Precisione}+\text{Richiamo}}
  $$

# Regressione logistica e modelli generativi e discriminativi

## Regressione logistica e legame con Naïve Bayes Gaussiano

La regressione logistica è un modello discriminativo: modella direttamente la probabilità della classe dato l'input, $P(Y\mid X)$, senza stimare la distribuzione delle feature. Nel caso binario, esprime la probabilità della classe 1 tramite la sigmoide applicata a una combinazione lineare delle feature:

$$
\log\frac{P(Y=1\mid X=x)}{P(Y=0\mid X=x)}
= w_0 + \sum_{i=1}^{n}w_i x_i
$$

$$
P(Y=1\mid X=x)
= \frac{1}{1+\exp\left[-\left(w_0+\sum_{i=1}^{n}w_i x_i\right)\right]}
= \sigma\left(w_0+\sum_{i=1}^{n}w_i x_i\right)
$$

La sigmoide è $\sigma(z)=1/(1+e^{-z})$. Con soglia di classificazione $0{,}5$, si predice la classe 1 quando:

$$
w_0+\sum_{i=1}^{n}w_i x_i \geq 0
$$

L'uguaglianza definisce il confine di decisione lineare, un iperpiano nello spazio delle feature.

Il legame con Naïve Bayes Gaussiano è un risultato teorico: nel caso binario con varianze uguali tra le classi, il modello generativo produce una probabilità di classe con la stessa forma logistica. La dimostrazione e l'ipotesi necessaria sono nella sezione [[Naïve Bayes Gaussiano#Caso binario con varianze uguali|Caso binario con varianze uguali]]. Questo non significa che la regressione logistica stimi Gaussiane o esegua la derivazione: apprende direttamente i pesi della combinazione lineare, mentre Naïve Bayes Gaussiano stima medie e varianze per classe.

## Addestramento della regressione logistica

I pesi $w_i$ vengono stimati massimizzando la verosimiglianza delle etichette di training, oppure, in modo equivalente, minimizzando la log-loss. In generale non esiste una soluzione analitica in forma chiusa, quindi i pesi vengono appresi con metodi iterativi di ottimizzazione.

Un aggiornamento di discesa del gradiente per massimizzare la log-verosimiglianza è:

$$
w_i \leftarrow w_i
+ \eta \sum_{\ell}
x_i^{(\ell)}
\left[
y^{(\ell)}-P(Y=1\mid x^{(\ell)};w)
\right]
$$

Qui $\eta$ è il tasso di apprendimento, $x_i^{(\ell)}$ è la feature $i$ dell'esempio $\ell$ e $y^{(\ell)}$ è la sua etichetta, codificata come 0 o 1. Il termine tra parentesi confronta l'etichetta corretta con la probabilità predetta: l'aggiornamento modifica i pesi per aumentare la probabilità assegnata alle etichette osservate. L'intercetta si aggiorna allo stesso modo usando una feature costante pari a 1.

Gli esempi possono essere usati in modi diversi per calcolare gli aggiornamenti:

- **Full batch**: il gradiente è calcolato usando l'intero dataset a ogni aggiornamento.
- **Stocastico o online**: si usa un solo esempio per aggiornamento.
- **Mini-batch**: si usa un piccolo gruppo di esempi per aggiornamento.

La regolarizzazione aggiunge un termine di penalizzazione all'obiettivo, per limitare la complessità del modello e ridurre l'overfitting. La penalizzazione L1 favorisce soluzioni sparse; la L2 penalizza maggiormente pesi di grande ampiezza.

## Confronto tra modelli generativi e discriminativi

| Caratteristica | Modello generativo, per esempio Naïve Bayes | Modello discriminativo, per esempio regressione logistica |
|---|---|---|
| Obiettivo | Modella $P(X\mid Y)$ e $P(Y)$, da cui ricava $P(Y\mid X)$. | Modella direttamente $P(Y\mid X)$ o la frontiera di decisione. |
| Stima dei parametri | Per le variabili discrete, usa frequenze relative; per Naïve Bayes Gaussiano, stima medie e varianze. | In genere ottimizza iterativamente i parametri, per esempio con discesa del gradiente. |
| Relazioni tra feature | Naïve Bayes assume indipendenza condizionale tra le feature data la classe. | Non richiede questa assunzione di indipendenza. |
| Uso | Può rappresentare la distribuzione dei dati per classe, oltre a usarla per classificare. | È orientata alla predizione dell'etichetta e alla stima della frontiera. |

## Estensioni dei metodi lineari

In spazi ad alta dimensione, un classificatore lineare può separare efficacemente i dati anche quando la separazione non è evidente nelle poche dimensioni osservabili. Le proprietà di separabilità dipendono comunque dai dati e dalla loro rappresentazione.

Per problemi con più di due classi, la regressione logistica si può estendere con la **regressione multinomiale**. La funzione softmax generalizza la sigmoide e converte un punteggio per ciascuna classe in probabilità che sommano a 1:

$$
P(Y=k\mid X=x)
= \frac{\exp(s_k(x))}
{\sum_{j=1}^{K}\exp(s_j(x))}
$$

Qui $s_k(x)$ è il punteggio assegnato alla classe $k$ e $K$ è il numero di classi.
