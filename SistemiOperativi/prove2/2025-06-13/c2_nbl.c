/*Dato un servizio di message passing asincrono costruire
un servizio di message passing completamente asincrono a
liste che abbia due metodi:*/
nbl_send(msg.t m, pid_t dest);
list of msg_t nbl_receive(pid_t sender);
/*Il servizio è completamente asincrono perché se non vi
sono messaggi che soddisfano la condizione richiesta
nbl_receive restituisce una lista vuota senza attendere.*/

list of msg_t q;

nbl_send(msg_t m, pid_t dest)
{
    asend(msg_t m, pid_t dest);
}
/*La chiamata nbl_receive deve restituire la lista di
tutti i messaggi ricevuti dal mittente specificato
(sender) o la lista di tutti i messaggi ricevuti se sender
è -1 (ANY).*/
list of msg_t nbl_receive(pid_t sender)
{
    list of msg_t ret;
    msg_t mess = areceive(sender);
    if (mess.pid == sender)
    {
        for (int i = 0; i < q.size(); i++)
            if (q[i].pid == sender)
                ret.append(q[i]);
        return ret;
    }
    if (sender == -1)
    {
        ret = q;
        return ret;
    }
    return [];
}
