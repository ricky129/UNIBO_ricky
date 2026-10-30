/*Dato un servizio di message passing asincrono
implementare un servizio di message passing testardo che
consegna solo i messaggi ricevuti due volte con il
medesimo contenuto da qualsiasi mittente (i due messaggi
uguali possono provenire da mittenti diversi). Il servizio
di message passing testardo prevede due funzioni: void
tsend(msg_t msg, pid_t dest) msg_t trecv(void) Il message
passing testardo ha lo stesso potere espressivo del
message passing asincrono?*/

void tsend(msg_t msg, pid_t dest)
{
    asend(msg, dest);
    asend(msg, dest);
}

msg_t trecv(void)
{
    msg_t mess_recv;

    while (1)
    {
        mess_recv = areceive(ANY);
        mess_recv in db ? return mess_recv : db.add(mess_recv);
    }
}
