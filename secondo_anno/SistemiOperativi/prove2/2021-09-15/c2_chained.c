/*Dato un servizio di message passing sincrono scrivere,
senza fare uso di processi server, un servizio di message
passing sincrono concatenato che abbia le seguenti
primitive:*/

void chained_send(T msg, list_of_pids dests);
T chained_recv(void);

typedef struct
{
    T payload;
    list_of_pids remaining_dests;
} chained_packet;

/*La funzione chained_send deve fare in modo che tutti i
processi indicati nella lista dests ricevano il messaggio.
Il processo che chiama la chained_send si blocca solo fino
a quando il primo processo della lista dests non chiama
una chained_recv, il primo si sblocca quando il secondo
chiama la chained_recv e così via.*/
void chained_send(T msg, list_of_pids dests)
{
    if (dests.empty())
        return;

    chained_packet p;
    p.payload = msg;
    p.remaining_dests = dests;

    // Estrae il primo destinatario e lo rimuove dalla lista
    pid_t first = p.remaining_dests.pop_front();

    // Si blocca finché 'first' non esegue chained_recv
    ssend(p, first);
    [cite:1521]
}

/*la funzione chained_recv riceve messaggi provenienti da
qualsiasi mittente*/
T chained_recv(void)
{
    // Riceve il pacchetto che include il messaggio e la catena rimanente
    chained_packet p = sreceive(ANY);
    [cite:1522]

        if (!p.remaining_dests.empty())
    {
        pid_t next = p.remaining_dests.pop_front();
        // Sblocca il mittente precedente e contemporaneamente
        // si blocca finché 'next' non riceve a sua volta
        ssend(p, next);
        [cite:1521, 1529]
    }

    return p.payload;
}