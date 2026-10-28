/*Scrivere il monitor synmsg che consenta uno scambio di
messaggi fra due processi in maniera sincrona. Il processo
produttore esegue il seguente codice.*/
/*
producer: process:
while True:
    msg_t msg = produce_new_msg()
    synmsg.send(&msg)

producer: process:
while True:
    msg_t msg
    synmsg.recv(&msg)
    consume_msg(&msg)*/
/*Come si vede le procedure entry hanno come parametro
l'indirizzo del messaggio: procedure entry void send(msg_t
*msg) procedure entry void recv(msg_t *msg) Il monitor
deve trasferire il contenuto del messaggio direttamente
fra i processi usando la funzione: void copymsg(msg_t
*src, msg_t *dest) (Il monitor non deve avere buffer di
tipo msg_t ma solo variabili di tipo puntatore a msg_t.)*/

msg_t *sendBuf, *recvBuf;
int ws = 0, wr = 0;
condition okToSend, okToRecv;

/*In questa implementazione è il primo arrivato a fare la
copia, dopo che è stato svegliato. Questo assicura sia che
nessun processo dello stesso tipo possa accedere alla
variabile condivisa, sia che ci sia il randez-vous.*/

void copymsg(msg_t *src, msg_t *dest)
{
    *dest = *src;
}


void send(msg_t *msg)
{
    if (wr == 0)
    {
        wr++;
        okToSend.wait();
        wr--;
        copymsg(recvBuf, msg);
    }
    else
    {
        sendBuf = msg;
        okToRecv.signal();
    }
}

void recv(msg_t *msg)
{
    if (ws == 0)
    {
        wr++;
        okToRecv.wait();
        wr--;
        copymsg(sendBuf, msg);
    }
    else
    {
        recvBuf = msg;
        okToSend.signal();
    }
}