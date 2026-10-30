/*Esercizio c.2: Un servizio di message passing sincrono
senza selezione del mittente prevede una API con due
funzioni:*/
sasend(msg_t msg, pid dest);
msg_t sarecv(void);
/*Dato quindi un servizio di message passing sincrono
senza selezione del mittente implementare un servizio di
message passing sincrono (standard, quello definito nel
corso) senza fare uso di processi server.*/

Queue<packet> q;

typedef struct
{
    msg_t msg;
    pid dest;
} packet;

/*La funzione sasend si blocca fino
a quando il messaggio msg non viene ricevuto dal processo
dest.*/
void ssend(msg_t msg, pid dest)
{
    sasend(<msg, getpid()>, dest);
}

/*La funzione sarecv restituisce il primo messaggio
ricevuto da qualsiasi mittente ed è bloccante se non ci
sono messaggi pendenti.*/
msg_t sreceive(pid_t snd)
{
    if (snd != ANY && q.count(snd) > 0)
        return q.dequeue(snd).msg;

    packet msg_recv;
    do
    {
        msg_recv = sarecv(); // presuppone che sarecv() ritorni un packet
        q.enqueue(msg_recv);
    } while (snd != ANY && msg_recv.dest != snd);
    return q.dequeue(msg_recv.dest).msg;
}