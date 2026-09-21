[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Dalla Sommatoria al Logaritmo Fattoriale

La presenza della produttoria nell’analisi asintotica deriva dall’applicazione delle proprietà dei logaritmi alla sommatoria dei costi di un ciclo.

### Passaggi matematici:

1. **Il costo della singola iterazione:**
Si consideri un ciclo `for` in cui una variabile $i$ varia da $1$ a $n$, ed esegue ad ogni passo un’operazione il cui costo dipende da $i$. Se tale operazione ha costo logaritmico $\Theta(\log i)$, il costo totale si ottiene sommando i costi di ciascuna iterazione:

ovvero:
    
    $$
    \Theta(\log 1) + \Theta(\log 2) + \dots + \Theta(\log n)
    $$
    
    $$
    \Theta \left( \sum_{i=1}^{n} \log i \right)
    $$
    
2. **Dalla sommatoria alla produttoria:**
Poiché la somma di logaritmi con la stessa base equivale al logaritmo del prodotto dei loro argomenti:

La sommatoria si trasforma in produttoria:
    
    $$
    \log(a) + \log(b) = \log(a \cdot b)
    $$
    
    $$
    \sum_{i=1}^{n} \log i = \log(1) + \log(2) + \dots + \log(n) = \log(1 \cdot 2 \cdot \dots \cdot n) = \log \left( \prod_{i=1}^{n} i \right)
    $$
    
3. **Dalla produttoria al fattoriale:**
Il prodotto dei primi $n$ numeri interi consecutivi corrisponde al fattoriale $n!$:
    
    $$
    \Theta(\log n!)
    $$
    
4. **Approssimazione finale:**
Applicando l’approssimazione di Stirling per il fattoriale nell’analisi asintotica, si ottiene infine che:
    
    $$
    \log(n!) = \Theta(n \log n)
    $$