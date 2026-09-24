/*passaggio di dati uno o centomila ma non nessuno.
Scrivere un monitor con due procedure entry:*/
put(T dato);
T get(void);
/*Esistono due tipi di processo: gli scrittori che
chiamano put e i lettori che chiamano la get. La put deve
fare in modo che tutti i lettori in attesa, qualora ve ne
siano, ricevano il dato passato come parametro. Se non ci
sono lettori in attesa la put deve attendere la prima
chiamata della procedure entry get e trasferire il dato.
Se ci sono già scrittori in attesa, il nuovo scrittore si
mette in coda (ordine FIFO). La get quindi se c'è uno
scrittore in attesa deve ritornare il dato del primo
scrittore in attesa (e sbloccare lo scrittore), altrimenti
deve attendere la prossima chiamata della procedure entry
put. Domanda ulteriore: è possibile implementare il
monitor con una sola variabile di condizione? Perché?*/

condition c;
Queue<T> buf;
int wp = 0, wg = 0;
T ret;

void put(T dato)
{
    if (wg == 0)
    {
        buf.enqueue(dato);
        ok.wait();
    }
    else
    {
        ret = dato;
        while (wg > 0)
        {
            wg--;
            ok.signal();
        }
    }
}

T get()
{
    T local_ret;
    if (buf.isEmpty())
    {
        wg++;
        ok.wait();
        return ret;
    }
    else
    {
        local_ret = buf.dequeue();
        ok.signal();
        return local_ret;
    }
}
