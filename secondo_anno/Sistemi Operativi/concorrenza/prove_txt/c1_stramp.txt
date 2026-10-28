/*Un buffer sincrono strampalato (bss) ha due procedure
entry:*/
void put(T value);
list of T get(void);
/*La entry put viene utilizzata per aggiungere un elemento
e la entry get per leggere tutti quelli disponibili. Se
più processi chiamano la put quando nessun processo è in
attesa per una get, rimangono tutti bloccati. Quando
successivamente un processo chiama la get riceve la lista
di tutti gli elementi inseriti con le put e tutti i
processi vengono sbloccati. Se il buffer è vuoto tutti i
processi che chiamano la get rimangono bloccati. quando un
processo chiama successivamente la put tutti i processi in
attesa per la get si sbloccano e ricevono lo stesso valore
di ritorno: una lista contenente il solo valore passato
come parametro alla put.*/

condition c;
int wp = 0, wg = 0;
Queue<T> values;
T single;

void put(T value)
{
    if (wg == 0)
    {
        wp++;
        values.append(value);
        c.wait();
        wp--;
    }
    else
    {
        for (int i = 0; i < wg; i++)
            c.signal();
        single = value;
    }
}

list of T get(void)
{
    if (values.isEmpty())
    {
        wg++;
        c.wait();
        wg--;
        return single;
    }
    for (int i = 0; i < wp; i++)
        c.signal();
    T ret[] = values;
    values.clear();
    return ret;
}