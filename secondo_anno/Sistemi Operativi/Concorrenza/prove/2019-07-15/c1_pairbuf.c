/*Scopo di questo esercizio è di scrivere un monitor
pairbuf che implementi un buffer illimitato ad
accoppiamento. Ogni processo che vuole scrivere un
elemento nel buffer chiama la funzione di entrata:*/
void put(T x);
/*mentre ogni processo che vuole leggere un elemento dal
buffer chiama la funzione:*/
T get(void);
/*Gli elementi devono essere consegnati in ordine FIFO.
Sia la get sia la put sono bloccanti. Solo quando il
numero degli scrittori che hanno chiamato la put è uguale
a quello dei lettori che hanno chiamato la get tutti i
processi in attesa vengono sbloccati. Quindi per esempio,
se un solo scrittore ha chiamato la put, quando arriva un
lettore entrambi vengono sbloccati, e il lettore riceverà
il valore passato come parametro dallo scrittore. Se vi
fossero 10 lettori in attesa occorrono 10 scrittori
perche' i 20 processi continuino l'esecuzione. Chi ha
chiamato la get per primo riceverà il dato passato dal
primo chiamante della put e così via in ordine FIFO.*/

T buf[];
condition ok;
int np = 0, ng = 0;
void put(T x)
{
    /*Inserisco il dato prima di andare in wait(), perché
    così sono sicuro che le varie get() estrarranno i dati
    in ordine, anche se si dovesse svegliare un processo
    put() al posto di un processo get().*/
    buf.enqueue(x);
    np++;
    if (ng != np)
        ok.wait();
    np--;
    ok.signal();
}

T get()
{
    ng++;
    if (ng != np)
        ok.wait();
    ng--;
    ok.signal();
    return buf.dequeue();
}
