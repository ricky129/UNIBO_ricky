/*Scopo di questo esercizio è di scrivere un monitor mbuf
che realizzi un buffer limitato dove ogni elemento venga
inserito con una molteplicità. In particolare mbuf deve
fornire le seguenti procedure entry:*/
void add(type data, int n);
// che inserisce il dato data con molteplicità n.
type get(void);
// che restituisce il primo dato disponibile. Il monitor
// deve soddisfare i seguenti vincoli:
/*• il buffer deve contenere al più MAXELEM elementi (ogni
operazione add aggiunge un elemento indipendentemente
dalla molteplicità n)*/
// • i dati vengono consegnati in ordine FIFO
/*• un dato inserito con molteplicità n deve essere
ricevuto da n processi: il monitor deve attendere che n
processi chiamino (o abbiano chiamato) la get e a quel
punto restituisce il dato a tutti e toglie l'elemento dal
buffer.*/

#define MAXELEM 10

typedef struct
{
    int n;
    type data;
    condition c;
} entry;

int buffer[MAXELEM], wa = 0, wg = 0;
condition okToAdd, okToGet;
Queue<entry> q;

void add(type data, int n)
{
    if (q.size() >= MAXELEM)
        okToAdd.wait();
    q.enqueue(data, n);
    if (wg >= q.peek().n)
        okToGet.signal();
}

type get()
{
    if (q.size() == 0 || wg <= q.peek().n)
    {
        wg++;
        okToGet.wait();
        wg--;
    }
    type ret = q.peek().data;
    q.peek().n--;
    /*Ogni processo della get se ce può farlo libera gli
    altri get.*/
    if (q.peek().n > 0)
        okToGet.signal();
    else
        okToAdd.signal();
    return ret;
}
