/*Sia dato un servizio di message passing asincrono
broadcast che fornisce due funzioni:*/
void absend(msg_type msg);
msg_type abrecv(void);
/*I messaggi spediti con la absend vengono ricevuti da
tutti i processi e la abrecv riceve i messaggi spediti da
ogni mittente. I messaggi di ogni mittente vengono
ricevuti il ordine FIFO. E’ possibile con il servizio a
diffusione implementare un servizio di message passing
asincrono senza fare uso di processi server? Se sì fornire
l’implementazione, se no (di)mostrare l’impossibilità.*/

typedef struct
{
    msg_t testo[];
    pid_t pid;
} chat;

/*coda di ogni processo dei messaggi con specifici
processi*/
Queue<chat> q;

void asend(msg_t m, pid_t dst)
{
    m.pid = dst;
    absend(m);
}

msg_t areceive(pid_t snd)
{
    while (1)
    {
        msg_t mess = abrecv();
        if (mess.pid != snd)
            q.append_at_pid(mess, mess.pid);
    }
}