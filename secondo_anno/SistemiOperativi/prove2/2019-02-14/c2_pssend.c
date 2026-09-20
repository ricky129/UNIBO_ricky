/*Sia dato un servizio di message passing asincrono. Senza
fare uso di processi server implementare un servizio di
message passing parzialmente sincrono (nel quale
l'operazione pssend blocchi il chiamante fino ad avvenuta
ricezione del messaggio e la operazione psreceive non sia
bloccante, quindi deve ritornare immediatamente "None" se
non è stato ricevuto alcun messaggio corrispondente alle
richieste).*/
typedef struct
{
    msg_t msg;
    pid_t rec;
} entry;

Queue<entry> q;

void pssend(msg_t msg, pid_t dest)
{
    asend(msg, dest);
    do
    {
        <msg, pid> = areceive(dest);
        q.append(<msg, pid>);
    } while (msg != ACK && pid != dest);
    /*Devo essere sicuro che l'ACK sia quello giusto.*/
}

msg_t psreceive(pid_t rec)
{
    if (q.count(rec) > 0)
    {
        asend(ACK, rec);
        return q.dequeue(rec);
    }
    asend("END", getpid());
    entry temp;
    do
    {
        temp = areceive(ANY);
        if (temp.pid == rec)
        {
            asend(ACK, temp.pid);
            return temp.msg;
        }
        q.enqueue(temp);
    } while (temp.msg != "END");
    return 'None';
}