/*Dato un servizio di message passing asincrono
implementare un servizio di message passing asincrono a
selezione di mittenti (samp) senza fare uso di processi
server. Il servizio samp ha due primitive:*/
sasend(message, destination);
sarecv(senders);
/*dove senders è un insieme. la sarecv restituisce il
primo messaggio che uno dei processi in senders ha spedito
al processo ricevente usando la sasend (o spedito da
qualsiasi processo se senders è vuoto).*/

Queue<msg_t, pid> recvBuffer;

void sasend(message, destination)
{
    asend(<getpid(), message>, destination);
}

msg_t sarecv(senders)
{
    msg_t mess;
    if (senders.isEmpty())
        recvBuffer.isEmpty() ? areceive(ANY) : return recvBuffer.dequeue().mess;
    else
    {
        for (int i = 0; i < recvBuffer.len(); i++)
            if (recvBuffer.get(i).pid in senders)
                return recvBuffer.extract(i).mess;
        while (1)
        {
            <mess, pid> = areceive(ANY);
            if (pid in senders)
                return mess;
            recvBuffer.enqueue(<mess, pid>);
        }
    }
}
