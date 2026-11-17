/*Implementare usando semafori ordinari (fair, fifo) un
servizio di semafori a priorità lifo che fornisca le
seguenti primitive:*/
void PLP(int prio);
void PLV();
/*PLP e PLV si devono comportare rispettivamente come P e
V. Quando la PLV deve riattivare un processo sceglie fra
quelli in attesa quello a priorità massima, nel caso siano
presenti più processi a priorità massima sceglie quello in
attesa da meno tempo.*/

int value;
int prios[];
semaphore mutex init 1, s init 0, q[] init 0;

typedef struct
{
    int prio;
    semaphore s init 0;
} entry;

void PLP(int prio)
{
    mutex.P();
    if (value == 0)
    {
        semaphore sem init 0;
        q.enqueue(<prio, sem>);
        mutex.V();
        sem.P();
    }
    else
        value--;
    mutex.V();
}

void PLV()
{
    int max_prio = 0, i_ret = 0;
    mutex.P();
    if (q.isEmpty())
    {
        value++;
        mutex.V();
    }
    else
    {
        for (int i = 0; i < q.len(); i++)
            if (q[i].prio >= max_prio)
            {
                i_ret = i;
                max_prio = q[i].prio;
            }
        // presupponendo che la V faccia anche dequeue().
        q[i_ret].V();
    }
}
