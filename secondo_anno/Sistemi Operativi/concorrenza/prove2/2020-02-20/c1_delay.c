// Il monitor delay deve fornire tre procedure entry:
boolean delay(unsigned int timeout);
int count(void);
void tick(void);
/*La funzione tick viene richiamata ad ogni millisecondo.
Un processo messo in attesa a causa di una delay attende
per un numero di millisecondi (tick) indicato nel
parametro. La procedure entry count deve restituire il
numero di processi attualmente in attesa a causa di una
delay. Scrivere delay.*/

int tick_act = 0, wp = 0;
condition c;

typedef struct
{
    int timeout;
    condition c;
} entry;

entry q[];

boolean delay(unsigned int timeout)
{
    wp++;
    condition new;
    q.append(<timeout, new>);
    new.wait();
    wp--;
    return true;
}

void tick()
{
    tick_act++;
    for (int i = 0; i < q.len(); i++)
    {
        q[i].timeout--;
        if (q[i].timeout == 0)
        {
            q[i].c.signal();
            q[i].remove();
        }
    }
}

int count()
{
    return wp;
}