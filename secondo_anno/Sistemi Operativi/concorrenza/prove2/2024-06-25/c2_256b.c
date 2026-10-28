/*Sia dato un sistema nel quale è presente un meccanismo
di message passing asincrono che consente di inviare
messaggi di lunghezza massima 256 byte e che ha le
seguenti primitive:*/
lasend(byte *msg, pid_t dest);
byte *larecv(pid_t sender);
/*I messaggi che larecv riceve da ogni mittente sono
consegnati in ordine FIFO. In tale sistema scrivere (senza
fare uso di processi server) un servizio di message
passing asincrono per messaggi di lunghezza arbitraria:
asend(msg_t *msg, pid_t dest) msg_t arecv(pid_t sender)
sapendo che sizeof(pid_t) vale 4 e che esistono funzioni
per calcolare la lunghezza di un messaggio e per scomporre
e ricomporre sottosequenze dei messaggi (definite per
queste funzioni l'API che ritenete più opportuna).*/

asend(msg_t *msg, pid_t dest)
{
    if (sizeof(msg) < 252)
        lasend(*msg, dest);
    else
    {
        int size = sizeof(msg) / 256 - 4;
        byte *mess[256][size] = msgtToBytes(&msg);
        byte *colonnaTemp[256];
        for (int i = 0; i < size; i++)
        {
            for (int j = 0; j < 256; j++)
                colonnaTemp[i] = mess[i][j];
            lasend(colonnaTemp, dest);
        }
    }
}

msg_t arecv(pid_t sender)
{
    do
    {
        byte *mess = larecv(dest);
    } while (mess != EOF);
    return bytesToMsg(mess);
}
