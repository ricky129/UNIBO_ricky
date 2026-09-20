/*Un servizio viene fornito in modalità client-server
usando message passing asincrono. Al fine di aumentare
l'efficienza si decide di usare molti server e un processo
dispatcher in grado di distribuire le richieste agli N
server. Quando un processo server è libero riceve dal
dispatcher la prossima richiesta da elaborare:*/
/*codice di ogni client (tanti!): .....
 asend(<getpid(), request>, dispatcher)
 result = arecv(dispatcher)
server process[i], i = 0, ..., N-1:
 request = arecv(dispatcher)
 result = compute(request)
 asend(<getpid(), result>, dispatcher)*/
/*Scrivere il processo dispatcher. (il dispatcher conosce
i pid di tutti i server).*/

/*Il dispatcher riceve dai client le richieste e le
distribuisce ai server, che mandano indietro al dispatcher
i risultati.*/

typedef struct
{
    int occupato;
    pid client;
    pid server;
    msg_t payload;
} socket;

typedef struct
{
    pid client;
    msg_t payload;
} queued_mess;

socket sockets[];
int server_pids[];
Queue<queued_mess> q;

void dispatcher()
{
    boolean assegnato = false;
    msg_t mess;
    msg_t messToClient;
    pid_t pidToSend;
    socket *curr_socket;
    while (1)
    {
        mess = areceive(ANY);
        if (mess.pid not in server_pids)
        {
            for (int i = 0; i < sockets.len(); i++)
                if (sockets[i].occupato == 0)
                {
                    sockets[i].client = mess.pid;
                    sockets[i].payload = mess.request;
                    assegnato = true;
                    asend(mess.request, sockets[i].server);
                    break;
                }
            if (!assegnato)
                q.enqueue(mess);
        }
        else
        {
            *curr_socket = *sockets.get_atserverpid(mess.pid);
            if (!q.isEmpty())
                <messToClient, pidToSend> = q.dequeue();
            else
            {
                pidToSend = curr_socket.client;
                messToClient = curr_socket.payload;
            }
            asend(messToClient, pidToSend);
            q.enqueue(curr_socket.payload, curr_socket.pid_client);
            curr_socket.client = 0;
            curr_socket->occupato = 0;
            curr_socket.payload = NULL;
        }
    }
}
