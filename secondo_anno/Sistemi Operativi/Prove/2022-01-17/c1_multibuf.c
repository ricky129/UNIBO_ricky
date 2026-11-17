/*Scrivere il monitor multibuf che implementi un buffer
limitato (MAX elementi) di oggetti di tipo T che
implementi le seguenti procedure entry:*/
void add(int n, T objexts[]);
void get(int n, T objects[]);
/*La funzione add deve aggiungere al buffer gli n oggetti
passati col parametro objects. La funzione get deve
predere dal buffer in modalità FIFO i primi n elementi
presenti nel buffer e copiarli negli elementi del vettore
objects. Entrambe le funzioni devono attendere che vi
siano le condizioni per poter essere completate: che ci
siano n elementi liberi per la add, che ci siano n
elementi nel buffer per la get. Non sono ammesse
esecuzioni parziali: mentre attendono le rispettive
condizioni nessun elemento può essere aggiunto o rimosso
dal buffer. La definizione del problema C.1 presenta casi
di possibile deadlock? quali?*/

#define MAX 10
T buf[MAX];
condition okToAdd, okToGet;

void add(int n, T objexts[])
{
    while (buf.size() - buf.len() < n)
        okToAdd.wait();
    int i = 0;
    for (int j = buf.size(); j < buf.len(); j++)
    {
        buf[j] = objexts[i];
        i++;
    }
    buf.size() += n;

    /*non ho bisogno di ricucire objexts perché mi è stata
    passata una copia*/

    okToGet.signal();
    okToAdd.signal();
}

void get(int n, T objects[])
{
    while (buf.size() < n)
        okToGet.wait();
    int i = 0;
    for (int j = objects.size(); j < n; j++)
    {
        buf[i] = objects[j];
        i++;
    }

    for (int i = 0; i < buf.len(); i++)
    {
        buf[i] = buf[i + n];
        buf[i + n] = NULL;
    }

    buf.size() -= n;

    okToGet.signal();
    okToAdd.signal();
}

/*I due while si potrebbero sostituire con degli if
implementando i contatori last_toAdd e last_toGet, per
tenere traccia della condizione necessaria per svegliare
l'altro eventuale processo in attesa (si potrebbe dare
priorità alla get()).*/