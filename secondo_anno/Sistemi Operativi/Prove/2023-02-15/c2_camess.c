/*Dato un servizio di message passing asincrono
implementare un servizio di message passing asincrono con
contatore che ha tre primitive:*/
#define ANY (pid_t)0;
void casend(pid_t dest, T msg);
T carecv(pid_t sender);
int cacount(pid_t sender);
/*Le primitive casend/carecv si devono comportare come la
asend/arecv. La primitiva cacount deve avere come valore
di ritorno il numero di messaggi che risultano in attesa
di essere consegnati dal processo mittente indicato come
paramentro. È possibile implementare un meccanismo di
message passing completamente asincrono dato il servizio
di message passing asincrono con contatore? (sì + come
oppure no + perché).*/

int waiting[];
database db;

// prima parte della consegna:

void casend(pid_t dest, T msg)
{
    asend(msg, dest);
}

T carecv(pid_t sender)
{
    if (cacount(sender) != 0)
        return db.dequeue(sender);
    do
    {
        /*ricevo tutti i messaggi destinati a me, da
        qualunque mittente*/
        T msg_temp = arecv(ANY);
        if (msg_temp != NULL)
            db.add(msg_temp);
    } while (cacount(sender) == 0);
    return db.dequeue(sender);
}

int cacount(pid_t sender)
{
    return db.count(sender);
}

// seconda:
T canbrecv(pid_t sender)
{
    if (cacount(sender) == 0)
        return NULL;
    
    return carecv(sender);
}