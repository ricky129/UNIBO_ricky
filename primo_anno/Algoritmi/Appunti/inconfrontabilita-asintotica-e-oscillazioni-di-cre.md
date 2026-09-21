[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Inconfrontabilità Asintotica e Oscillazioni di Crescita

In ambito di complessità computazionale, due funzioni si dicono **asintoticamente non confrontabili** quando **nessuna delle due rappresenta un limite asintotico superiore o inferiore per l’altra**.

A differenza dell’ordinamento totale dei numeri reali (dove sussiste sempre una relazione di uguaglianza o disuguaglianza), per gli ordini di crescita asintotica questo principio non è universalmente valido.

Un esempio classico è il confronto tra le funzioni **$f(n) = n$** e **$g(n) = n^{\sin(n)+1}$**. Queste due funzioni non sono confrontabili perché il valore del seno oscilla continuamente tra $-1$ e $1$ al crescere di $n$:
* $f(n)$ **non è** $O(g(n))$: quando $\sin(n) = -1$, la funzione diventa $g(n) = n^0 = 1$. In questo caso, $n$ cresce molto più velocemente di $1$, quindi $g(n)$ non può limitare superiormente $f(n)$.
* $f(n)$ **non è** $\Omega(g(n))$: quando $\sin(n) = 1$, la funzione diventa $g(n) = n^2$. In questo caso, $n$ cresce molto più lentamente di $n^2$, quindi $g(n)$ non può limitare inferiormente $f(n)$.

Poiché le due funzioni si intersecano infinite volte e nessuna domina asintoticamente l’altra per $n$ sufficientemente grande, risultano non confrontabili con le classiche notazioni $O$, $\Omega$ o $\Theta$.