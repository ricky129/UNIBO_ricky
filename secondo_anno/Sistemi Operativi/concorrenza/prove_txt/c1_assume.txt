// Scrivere il monitor collocamento:
void cercolavoro(char *nome, char *skill);
char *assumo(char *skill);
/*Quando un processo chiama la cercolavoro si mette in
attesa di una richiesta di lavoro e rimane bloccato nel
monitor fino a che non è stato assunto. Nella cercolavoro
viene indicato il nome dell'aspirante lavoratore la sua
capacità (skill). Un datore di lavoro con necessità di
personale chiama la assumo specificando la capacità
richiesta. Se c'è in attesa almeno un aspirante lavoratore
con quella specifica capacità (uguale valore di skill), il
datore di lavoro riceve il nome del nuovo dipendente ed
entrambi i processi escono dal monitor. Nel caso non ci
siano richieste compatibili il datore di lavoro si blocca
nel monitor attendendo un lavoratore con la capacità
cercata. Quando arriva il lavoratore che soddisfa le
richieste si sbloccano entrambi i processi lavoratore e
datore di lavoro. La assumo restituisce in ogni caso il
nome del dipendente da assumere.*/

typedef struct
{
    char *lavoro; // chiave
    Queue<char *> nomi;
    int wd;
    int wl;
    condition ok;
} lavoro;

/*presuppongo che sia piena di structs lavoro già
inizializzate*/
lavoro coda[];

void cercolavoro(char *nome, char *skill)
{
    curr_lavoro = coda.get(lavoro);
    *curr_lavoro.nomi.enqueue(nome);
    if (curr_lavoro.wd == 0)
    {
        curr_lavoro.wl++;
        curr_lavoro.ok.wait();
        curr_lavoro.wl--;
    }
    else
        curr_lavoro.ok.signal();
}

char *assumo(char *skill)
{
    curr_lavoro = coda.get(lavoro);
    if (curr_lavoro.wl == 0)
    {
        curr_lavoro.wd++;
        curr_lavoro.ok.wait();
        curr_lavoro.wd--;
    }
    else
        curr_lavoro.ok.signal();
    return *curr_lavoro.nomi.dequeue();
}
