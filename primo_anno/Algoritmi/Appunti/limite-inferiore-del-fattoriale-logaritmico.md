[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Limite Inferiore del Fattoriale Logaritmico

Per dimostrare che $\log(n!) = \Omega(n \log n)$, si procede costruendo matematicamente un limite inferiore (lower bound) per il fattoriale $n!$.

L’idea logica centrale è **scartare la metà più piccola dei termini del fattoriale per facilitare il calcolo**. Il fattoriale è definito come il prodotto di tutti i numeri da $n$ a 1:
$n! = n \cdot (n-1) \cdot (n-2) \cdots 2 \cdot 1$.

Se consideriamo solo la prima metà dei termini (i fattori più grandi, da $n$ fino a $n/2$) e scartiamo la restante metà, otteniamo un valore strettamente minore del fattoriale completo :
$n! \ge n \cdot (n-1) \cdots \frac{n}{2}$.

In questa porzione di moltiplicazione ci sono esattamente $n/2$ termini. Poiché **il termine più piccolo tra questi è proprio $n/2$, possiamo sostituire ciascuno dei fattori con $n/2$**, ottenendo una quantità ancora più piccola :
$n! \ge \frac{n}{2} \cdot \frac{n}{2} \cdots \frac{n}{2} = \left(\frac{n}{2}\right)^{\frac{n}{2}}$.

A questo punto, avendo trovato un limite inferiore per $n!$, possiamo applicare il logaritmo a entrambi i membri della disuguaglianza :
$\log(n!) \ge \log\left(\left(\frac{n}{2}\right)^{\frac{n}{2}}\right)$.

Sfruttando la proprietà dei logaritmi che permette di “portare fuori” l’esponente come coefficiente moltiplicativo, l’equazione diventa:
$\log(n!) \ge \frac{n}{2} \log\left(\frac{n}{2}\right)$.

Asintoticamente, ignorando il fattore moltiplicativo costante $1/2$ e la costante sottrattiva dentro il logaritmo, **l’espressione $\frac{n}{2} \log\left(\frac{n}{2}\right)$ cresce alla stessa velocità di $n \log n$**.
Avendo dimostrato matematicamente che la nostra funzione di partenza domina o cresce almeno quanto un’espressione proporzionale a $n \log n$, possiamo concludere che **$\log(n!) = \Omega(n \log n)$**.

Inoltre, combinando questo risultato con il fatto evidente che $n! \le n^n$ (da cui $\log(n!) \le n \log n$, ovvero $O(n \log n)$), le slide dimostrano che l’ordine di grandezza esatto è in realtà $\log(n!) = \Theta(n \log n)$.