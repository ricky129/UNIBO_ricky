# Alberi di decisione e concetti d'esame

## Apprendimento supervisionato e feature

Nell'apprendimento supervisionato il modello impara una funzione da esempi di training composti da coppie input-output. Non è necessaria la supervisione continua di un esperto durante il training. Le **feature** sono le proprietà usate come input per descrivere gli esempi.

Le *deep features* sono rappresentazioni ricavate automaticamente dai dati o da feature di livello precedente.

## Entropia e cross-entropy

L'entropia misura l'incertezza di una distribuzione discreta:

$$
H(P)=-\sum_i p_i\log_2 p_i
$$

Con $n$ possibili esiti, varia da 0 a $\log_2 n$: è minima quando tutta la probabilità è concentrata su un esito e massima quando gli esiti sono equiprobabili. Ridurre l'entropia concentra la distribuzione sui casi più probabili; aumentarla la rende più uniforme.

La cross-entropy tra la distribuzione reale $P$ e quella predetta $Q$ è:

$$
H(P,Q)=-\sum_i p_i\log_2 q_i
=H(P)+D_{\mathrm{KL}}(P\|Q)
$$

È la log-loss media assegnata da $Q$ a dati distribuiti secondo $P$. Con $P$ fissata, è minima quando $Q=P$. Non è simmetrica: in generale $H(P,Q)\ne H(Q,P)$.

Per esempio, se $P=(1/4,1/2,1/4)$, allora $H(P)=3/2$ bit. Per $P=(3/8,1/2,1/8)$ e $Q=(1/2,1/4,1/4)$, la cross-entropy è:

$$
H(P,Q)
=-\frac{3}{8}\log_2\frac{1}{2}
-\frac{1}{2}\log_2\frac{1}{4}
-\frac{1}{8}\log_2\frac{1}{4}
=\frac{13}{8}\text{ bit}
$$

## Alberi di decisione

Un albero seleziona feature e soglie per suddividere i dati in gruppi; può usare feature discrete o continue. Ha costo di predizione basso e, con struttura sufficiente, può rappresentare qualunque funzione di classificazione su un insieme finito di input. Un albero profondo può però andare in overfitting.

Con feature discrete, un albero che non ripete una feature lungo lo stesso percorso ha profondità non superiore al numero di feature. Per scegliere una suddivisione si può usare il guadagno d'informazione, cioè la riduzione dell'entropia:

$$
I(X;Y)=H(Y)-H(Y\mid X)
$$

La mutua informazione è simmetrica, misura quanto conoscere $X$ riduce l'incertezza su $Y$ e può guidare la selezione delle feature.

## Random forest

Una random forest è un metodo *ensemble* che combina molti alberi. Costruisce alberi diversi usando campioni diversi dei dati (*bagging*) e sottoinsiemi casuali di feature. La combinazione riduce l'instabilità e tende a mitigare l'overfitting degli alberi singoli, ma non rende il modello più interpretabile di un singolo albero.
