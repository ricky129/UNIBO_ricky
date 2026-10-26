# Dai prodotti alle somme

Per probabilità e punteggi positivi, il logaritmo trasforma un prodotto in una somma:

$$
\log\left(\prod_{i=1}^{n}p_i\right)
=\sum_{i=1}^{n}\log(p_i)
$$

Poiché il logaritmo è crescente, questa trasformazione conserva l'ordinamento dei punteggi e quindi l'argomento che massimizza un prodotto. La somma dei logaritmi è anche più stabile numericamente del prodotto di molte probabilità piccole.

In Naïve Bayes si usa per confrontare i punteggi delle classi: vedi [[Appunti_snelli/Naïve Bayes#Predizione|la formula di predizione]]. La proprietà è generale, ma la fattorizzazione nelle singole feature dipende dall'assunzione di indipendenza condizionale del modello.
