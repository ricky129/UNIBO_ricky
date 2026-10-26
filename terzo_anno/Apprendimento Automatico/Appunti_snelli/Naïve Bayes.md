# Naïve Bayes

## Distribuzione congiunta e probabilità condizionata

La distribuzione congiunta descrive la probabilità di tutte le combinazioni di valori delle variabili. Da essa si possono ricavare probabilità marginali e condizionate, ma il numero di combinazioni cresce rapidamente con il numero di feature.

Per due eventi, se $P(B)>0$:

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}
$$

Per la regola della catena:

$$
P(X_1,X_2\mid Y)
=P(X_1\mid X_2,Y)P(X_2\mid Y)
$$

## Assunzione di indipendenza condizionale

Naïve Bayes è un classificatore **generativo**: stima la distribuzione delle feature data la classe, $P(X\mid Y)$, e la probabilità a priori $P(Y)$, quindi applica Bayes per classificare. Si chiama *naïve* perché assume che le feature siano indipendenti condizionatamente alla classe:

$$
P(X_i\mid X_1,\dots,X_{i-1},Y)=P(X_i\mid Y)
$$

Con questa ipotesi, la distribuzione congiunta si fattorizza:

$$
P(X_1,\dots,X_n\mid Y)
=\prod_{i=1}^{n}P(X_i\mid Y)
$$

L'indipendenza condizionale è una semplificazione, non un requisito perché l'algoritmo possa essere usato. Se è poco plausibile, il classificatore può comunque funzionare, ma le probabilità stimate possono essere meno accurate.

La stessa ipotesi è usata per le feature continue nel [[Appunti_snelli/Naïve Bayes Gaussiano|Naïve Bayes Gaussiano]].

## Parametri e addestramento

Il training usa esempi etichettati per stimare:

- La probabilità a priori di ciascuna classe: $\pi_k=P(Y=y_k)$.
- Le probabilità delle feature condizionate alla classe: $\theta_{ijk}=P(X_i=x_{ij}\mid Y=y_k)$.

La massima verosimiglianza dà frequenze relative: la prior è la frazione di esempi della classe; la probabilità condizionata è la frazione di esempi di quella classe con il valore della feature. Il modello conserva queste stime aggregate, non una probabilità calcolata separatamente per ogni riga.

### Numero di parametri

Con $K$ classi e $n$ feature booleane, Naïve Bayes richiede $Kn$ parametri per le feature e $K-1$ parametri liberi per le prior, per un totale di:

$$
Kn+(K-1)
$$

Per 5 classi e 3 feature booleane occorrono quindi $5\cdot3+4=19$ parametri.

Senza l'assunzione d'indipendenza, una distribuzione congiunta di $n$ feature booleane richiede $2^n-1$ parametri liberi per classe. Con $K$ classi, incluse le prior, il totale è:

$$
K(2^n-1)+(K-1)
$$

Per feature discrete con $r_i$ valori possibili, il numero di parametri Naïve Bayes è $K\sum_i(r_i-1)+(K-1)$.

## Predizione

Per un nuovo esempio $x=(x_1,\dots,x_n)$ si sceglie la classe col punteggio a posteriori più alto:

$$
\hat y=\arg\max_{y_k}
\pi_k\prod_{i=1}^{n}P(X_i=x_i\mid Y=y_k)
$$

Il prodotto è proporzionale alla probabilità a posteriori della classe; per ottenere probabilità normalizzate servirebbe dividere per la probabilità marginale dell'esempio. In pratica si può confrontare il logaritmo del punteggio, che trasforma il prodotto in una somma e riduce l'underflow. La trasformazione è spiegata in [[Appunti_snelli/Da prodotti a log]]. Un'applicazione tipica per dati testuali è la [[Appunti_snelli/Classificazione di documenti|classificazione di documenti]].
