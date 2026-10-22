# Naïve Bayes

## Dipendenza tra le feature e regola della catena

Per calcolare la probabilità congiunta di due feature $X_1$ e $X_2$ dato che la classe è $Y$, si può applicare la regola della catena:

$$
P(X_1, X_2 \mid Y) = P(X_1 \mid X_2, Y) \, P(X_2 \mid Y)
$$

In generale, il valore di $X_1$ può dipendere da quello di $X_2$ anche quando si conosce la classe $Y$. Per esempio:

1. **Riconoscimento di immagini: cifre MNIST.** Se $Y$ indica che l'immagine rappresenta un 8, e $X_1$ e $X_2$ indicano che due pixel adiacenti sono neri, sapere che $X_1$ è nero può rendere più probabile che lo sia anche $X_2$. I pixel che formano una cifra tendono a disporsi in linee e curve continue.
2. **Diagnostica medica.** Se $Y$ indica la presenza di polmonite, febbre alta e tosse grassa possono ancora essere associate: conoscere un sintomo può dare informazioni sull'altro.
3. **Classificazione dello spam.** Se $Y$ indica un'email di spam, la presenza di «Sconto» può rendere più probabile la presenza di «Percento». Le parole di un testo non compaiono sempre in modo indipendente.

Con molte feature, modellare tutte le dipendenze condizionate alla classe diventa complesso. Naïve Bayes semplifica il problema assumendo che le feature siano indipendenti una dall'altra una volta nota la classe.

## Assunzione di indipendenza condizionale

L'assunzione *naïve* consiste nel considerare ogni feature indipendente dalle altre, condizionatamente alla classe. Per due feature:

$$
P(X_1 \mid X_2, Y) = P(X_1 \mid Y)
$$

Di conseguenza:

$$
P(X_1, X_2 \mid Y) = P(X_1 \mid Y) \, P(X_2 \mid Y)
$$

Per $n$ feature, la distribuzione congiunta condizionata alla classe si fattorizza così:

$$
P(X_1, X_2, \dots, X_n \mid Y)
= \prod_{i=1}^{n} P(X_i \mid Y)
$$

L'ipotesi è spesso una semplificazione, non una descrizione letterale dei dati. Permette però di stimare un numero molto più contenuto di parametri.

La stessa ipotesi si usa con feature continue nel [[Naïve Bayes Gaussiano|Naïve Bayes Gaussiano]].

## Numero di parametri

Supponiamo che le $n$ feature siano booleane e che anche la classe $Y$ abbia due valori.

### Senza indipendenza condizionale

Per ogni valore della classe, le $n$ feature possono assumere $2^n$ combinazioni. Le probabilità delle combinazioni devono sommare a 1, quindi occorrono $2^n - 1$ parametri liberi per ciascuna classe, ossia: $2(2^n-1)$ parametri per le distribuzioni delle feature condizionate alla classe. Questo conteggio non include i parametri della distribuzione a priori delle classi. Per esempio, con 784 pixel booleani, come in un'immagine MNIST di $28 \times 28$, il numero di parametri sarebbe $2(2^{784} - 1)$, una quantità impraticabile da stimare.

### Con l'indipendenza condizionale

Con Naïve Bayes basta stimare, per ogni feature e per ogni classe, la probabilità che la feature valga 1. Poiché la feature è booleana, la probabilità che valga 0 è il complemento:

$$
P(X_i = 0 \mid Y = y_k) = 1 - P(X_i = 1 \mid Y = y_k)
$$

Servono quindi $2n$ parametri per le distribuzioni delle feature condizionate alla classe. Anche in questo caso, il conteggio esclude le probabilità a priori delle classi: per due classi, queste richiedono un ulteriore parametro libero.

Con 784 feature e due classi si hanno 1.568 parametri condizionali, oltre al parametro della distribuzione a priori delle classi.

## Apprendimento e stima dei parametri

Per addestrare un classificatore Naïve Bayes, nel training vengono calcolati e salvati per ogni classe esempi etichettati per stimare i parametri del modello:

- La probabilità a priori della classe $y_k$:

  $$
  \pi_k = P(Y = y_k)
  $$

- La probabilità che la feature $X_i$ assuma il valore $x_{ij}$, dato che la classe è $y_k$:

  $$
  \1_{ijk} = P(X_i = x_{ij} \mid Y = y_k)
  $$

Qui $x_{ij}$ indica il valore $j$-esimo possibile della feature $X_i$. Per feature discrete, ogni insieme di probabilità (per esempio, i valori di $\theta_{ijk}$ al variare di $j$) deve sommare a 1.

### Stima per massima verosimiglianza

La massima verosimiglianza è il criterio usato per scegliere i parametri che rendono più probabili i dati di training osservati. Sia $\mathcal D$ un insieme di $N$ esempi etichettati. La verosimiglianza del dataset, sotto il modello Naïve Bayes, è:

$$
L(\pi,\theta;\mathcal D)
= \prod_{m=1}^{N}
\left[
\pi_{k(m)}
\prod_{i=1}^{n}
\theta_{i,j_i(m),k(m)}
\right]
$$

Per l'esempio $m$, $k(m)$ è l'indice della sua classe e $j_i(m)$ indica quale valore della feature $X_i$ è stato osservato. Ogni fattore tra parentesi è la probabilità assegnata dal modello a quell'esempio. Il prodotto $L$ è la probabilità congiunta di osservare l'intero dataset, assumendo che gli esempi siano indipendenti tra loro.

La stima di massima verosimiglianza sceglie i parametri che massimizzano questa quantità $L$:

$$
(\hat{\pi},\hat{\theta})
= \arg\max_{\pi,\theta} L(\pi,\theta;\mathcal D)
$$

Si può quindi massimizzare la log-verosimiglianza $\ell$, cioè il logaritmo della verosimiglianza $L$:

$$
\ell(\pi,\theta;\mathcal D)
= \log L(\pi,\theta;\mathcal D)
= \sum_{m=1}^{N}
\left[
\log \pi_{k(m)}
+ \sum_{i=1}^{n} \log \theta_{i,j_i(m),k(m)}
\right]
$$

Poiché il logaritmo è crescente, massimizzare $\ell$ dà gli stessi parametri che massimizzano $L$. La somma è più comoda da calcolare del prodotto e riduce i problemi numerici dovuti a molti fattori piccoli. Risolvendo questa massimizzazione per le distribuzioni discrete si ottengono le frequenze relative:
$$
\hat{\pi}_k
= \frac{\#\{m : y^{(m)}=y_k\}}{N}
$$
$$
\hat{\theta}_{ijk}
= \frac{\#\{m : x_i^{(m)}=x_{ij},\, y^{(m)}=y_k\}}
{\#\{m : y^{(m)}=y_k\}}
$$
Quindi $\hat{\pi}_k$ è la frazione di esempi di training appartenenti alla classe $y_k$, mentre $\hat{\theta}_{ijk}$ è la frazione di esempi di quella classe in cui $X_i$ assume il valore $x_{ij}$. Il cappello indica che si tratta di una stima ricavata dai dati.
La stima per massima verosimiglianza non applica automaticamente correzioni ai conteggi: se una combinazione non compare nei dati, la probabilità stimata può essere zero.
## Classificazione di una nuova istanza con Naïve Bayes
Di fronte a un nuovo dato con attributi $x_1, \dots, x_n$, il classificatore Naïve Bayes combina la frequenza base della classe con la probabilità che quel dato abbia i dati attributi (in virtù dell'indipendenza condizionale) e assegna al dato la classe statisticamente più probabile.
$$
y^{\text{new}}
= \arg\max_{y_k}
P(Y = y_k) \prod_{i=1}^{n} P(X_i = x_i \mid Y = y_k)
$$
### Esempio: classificazione di un'email
Supponiamo di confrontare le classi Spam e Non Spam usando la probabilità a priori e le probabilità di osservare le parole «Sconto» e «Offerta». Le quantità seguenti sono i logaritmi dei punteggi Naïve Bayes:
Per Spam:
$$
\log(0.6) + \log(0.10) + \log(0.05) \approx -5.81
$$
Per Non Spam:
$$
\log(0.4) + \log(0.01) + \log(0.001) \approx -12.44
$$
Poiché $-5.81 > -12.44$, il modello predice Spam.
Questa formula e la sua fattorizzazione in termini delle singole feature sono specifiche del classificatore Naïve Bayes. Per calcolare il punteggio si può però usare una trasformazione più generale, descritta nella sezione seguente.
## Punteggio logaritmico per la classificazione
Durante la predizione, si confronta per ogni classe il punteggio non normalizzato dato dalla probabilità a priori e dalla probabilità delle feature osservate. La trasformazione di un prodotto in una somma tramite i logaritmi è utile in generale quando si devono calcolare o confrontare prodotti di probabilità. La proprietà è approfondita in [[Da prodotti a log]]:
$$
\log\left(\prod_{i=1}^{n} p_i\right)
= \sum_{i=1}^{n} \log(p_i)
$$
Poiché il logaritmo è una funzione crescente, sostituire un punteggio positivo con il suo logaritmo non ne cambia l'ordinamento. Inoltre, sommare logaritmi evita i problemi numerici che possono verificarsi moltiplicando molte probabilità piccole.

Nel metodo Naïve Bayes, questa proprietà trasforma il calcolo del punteggio di una singola istanza:
$$
y^{\text{new}}
= \arg\max_{y_k}
\left[
\log(\pi_k) +
\sum_{i=1}^{n} \log P(X_i = x_i \mid Y = y_k)
\right]
$$
La classe con il punteggio più alto è la predizione. La fattorizzazione delle probabilità condizionate è l'assunzione specifica di Naïve Bayes; il passaggio da prodotto a somma è invece una proprietà generale dei logaritmi. Non va confusa con la stima per massima verosimiglianza: qui si usa il logaritmo per confrontare le classi di una nuova istanza, mentre nel training la massima verosimiglianza serve a stimare i parametri dai dati osservati.
## Esempio di predizione: Play Tennis
Consideriamo la nuova istanza:
$$
\text{Outlook}=\text{Sunny},\quad
\text{Temperature}=\text{Cool},\quad
\text{Humidity}=\text{High},\quad
\text{Wind}=\text{Strong}
$$
Confrontiamo i punteggi non normalizzati per le due classi, Yes e No:
$$
\begin{aligned}
P(\text{Yes}) &\cdot
P(\text{Sunny} \mid \text{Yes}) \cdot
P(\text{Cool} \mid \text{Yes}) \cdot
P(\text{High} \mid \text{Yes}) \cdot
P(\text{Strong} \mid \text{Yes}) \\
&= \frac{9}{14} \cdot \frac{2}{9} \cdot \frac{3}{9} \cdot \frac{3}{9} \cdot \frac{3}{9}
\approx 0.0053
\end{aligned}
$$
$$
\begin{aligned}
P(\text{No}) &\cdot
P(\text{Sunny} \mid \text{No}) \cdot
P(\text{Cool} \mid \text{No}) \cdot
P(\text{High} \mid \text{No}) \cdot
P(\text{Strong} \mid \text{No}) \\
&= \frac{5}{14} \cdot \frac{3}{5} \cdot \frac{1}{5} \cdot \frac{4}{5} \cdot \frac{3}{5}
\approx 0.0206
\end{aligned}
$$
Il punteggio per No è maggiore, quindi la predizione è **No**. I valori sono punteggi non normalizzati: basta confrontarli per scegliere la classe.
# Limitazioni
Naïve Bayes smette di funzionare quando le probabilità prese in considerazione sono booleane, perché la probabilità calcolata da Naïve Bayes per la classe A e per la classe B sarà sempre identica:
Supponiamo di avere un insieme di immagini random, con pixels a valori 0 0 1.
Scegliamo due pixel $p_1$ e $p_2$. Vogliamo classificare I'immagine nella categoria A se $p_1$ e $p_2$ e nella categoria B altrimenti.
Per prendere una decisione su una nuova immagine con pixel $p_1, p_2$, Naïve Bayes applica l'assunzione di **indipendenza condizionale** e calcola la verosimiglianza moltiplicando le probabilità dei singoli pixel isolati:

- **Verosimiglianza per la Categoria A**: $$P(p_1, p_2 \mid A) = P(p_1 \mid A) \cdot P(p_2 \mid A) = 0.5 \cdot 0.5 = \mathbf{0.25}$$
- **Verosimiglianza per la Categoria B**: $$P(p_1, p_2 \mid B) = P(p_1 \mid B) \cdot P(p_2 \mid B) = 0.5 \cdot 0.5 = \mathbf{0.25}$$
