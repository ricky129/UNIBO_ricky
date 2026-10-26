# Classificazione di documenti con Naïve Bayes

Si rappresenta un documento tramite le parole del vocabolario e si stima la probabilità di ciascuna parola per classe. Nel modello bag-of-words la posizione delle parole non conta; il punteggio di una classe usa il numero di occorrenze di ogni parola:

$$
\text{score}(y_k)
=\log P(Y=y_k)
+\sum_j n_j\log P(w_j\mid Y=y_k)
$$

$n_j$ è il numero di occorrenze della parola $w_j$ nel documento. Si predice la classe con il punteggio maggiore. La somma deriva dal passaggio al logaritmo, mentre l'uso del prodotto delle probabilità delle parole si basa sull'indipendenza condizionale di Naïve Bayes: [[Appunti_snelli/Naïve Bayes#Assunzione di indipendenza condizionale|ipotesi del modello]].
