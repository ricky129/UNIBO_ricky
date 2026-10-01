# Differenti classi di problemi di apprendimento
## Apprendimento supervisionato
???
# Features
Informazioni/proprietà che descrivono i dati. Possono essere utili come no, e.g., la storia clinica di un paziente o gli interessi personali. Per un'immagine si può fare che ogni pixel ha come features le intensità di ogni colore primario. 
## Apprendimento non supervisionato o approccio deep o deep learning
Ai dati non sono state date etichette e categorie, sono grezzi. Certe volte il modello riesce a fare questo processo da sola. Attarverso questo procedimento il modello può trovare le vicinanze tra dati e cluster, eccetera, quindi opera sulla **distribuzione** di questi dati. Non usa la distribuzione gaussiana ma la **distribuzione campionaria**.
Questo sistema trova nuove features e anche nuove features che collegano le varie features, creando dei **layers** che rendono più profonda/complessa la rete neureale.
![[Pasted image 20260925133414.png]]
## **Apprendimento con rinforzo** (non ne parleremo)
Ho una funzione di stato e associando l'input all'output imparo il comportamento, ovvero come interpretare questi dati, e.g., come si gioca a un gioco. Al modello viene dato una 'ricompensa' come l'aumento dei punti quando fa una buona mossa, e 'muore nel gioco' quando fa un'azione sbagliata.
### Software
Useremo pytorch e tensor flow come backend e keras come frontend.
# Entropia
(log in base 2)
L'entropia è la quantità media di informazione prodotta da una sorgente stocastica di dati. ricevo dei valori discreti, posso quantificare qual è l'informazione media trasmessa da questa sorgente (Shannon)? Devo trovare una distribuzione matematica di contenuto informativo. Tanto più cresce la probabilità tanto meno considero quell'informazione. Trovo la media pesata dei valori che può assumere la mia variabile aleatoria, ovvero la formula di sotto dell'entropia. La distribuzione dei caratteri ASCII,  è bilanciata perché tutti i caratteri usano lo stesso numero di bit => la sua entropia è minore.
Misura il grado di disordine della informazione. e.g., assegnando a un nodo un attributo e creando un nodo figlio per ogni possibile valore di X_i e propagare i dati verso i figli a seconda del loro valore, calcola quanto i dati sono concentrati in una classe o l'altra.
![[Pasted image 20260925143925.png]]
![[Pasted image 20260925143945.png]]![[Pasted image 20260925143957.png]]
s
esempio:
$$P(X=1) = 1$$
$$P(X=0)=0$$
$$H=-(P(x=0)\times \log{P(X=0)}+P(X=1)\times \log{P(X)=1})$$
Il valore minimo, il caso in cui si è più ordinati possibile, è quando i dati sono tutti raccolti in una sola classe.
esempio:
$$P(X=i)\times \log(P(X=i))$$
$$\frac{1}{n}\times \log(\frac{1}{n})=-n\times \frac{1}{n}\times \log(\frac{1}{n})$$

L'entropia nel caso generale va da 0 a log n.
entropia bilanciata: entrambe le entropie dei due casi entrano nel calcolo dell'entropia bilanciata. moltiplico la prima entropia per la probabilità di entrare in quel caso e stessa cosa per il secondo, poi sommo i due prodotti.

// recuperare appunti da gambero su telegram

aggiungere alla loss una funzione di entropia per essere più discriminativo nelle scelte, sennò diminuirla/toglierla per avere più spread.

regola di classificazione: per classificare il mio dato devo confrontare x2 con x3 (le ultime due features), se sono diverse le classifico 1 sennò 0. esempio: \[1,0,0,0] = 0, \[1010] = 1. Le prime due features sono lì perché erano nel training set dato ma nel nostro caso possono non avere importanza.
Per fare il training:
- tree.DecisionTreeClassifier(...)
- clf.fit(...)
# Foresta di alberi di decisione
Insieme di modelli, tra cui posso dare più peso ad alcuni di essi. **ensmeble**: uso delle foreste di modelli, e.g., reti neurali, e ottengo prestazioni migliori rispetto a un grande modello unico. Posso creare le foreste in due modi diversi o usarli entrambi:
- **bagging**: uso sempre dei sottoinsiemi diversi dei miei dati, aumenta la robustezza perché ogni albero è nato da dei dati leggeremente diversi quindi evito l'overfitting;
- **feature randomness**: non gioco sui dati ma sulle features, alleno i modelli mascherando alcune features selettivamente. Da 10 modelli alleno 10 modelli diversi, ognuno senza una feature (diversa) di input, tipo 'dammi la risposta senza usare questa specifica feature'.
# Approccio probabilistico
