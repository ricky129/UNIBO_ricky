/*Una fabbrica usa 16 tipi di componenti (es. ruota telaio
scocca sellino catena ....). Ogni volta che occorre
costruire un prodotto occorre prendere dal magazzino le
parti necessarie, e.g. per fare un go-kart occorre una
scocca e 4 ruote, per fare una bicicletta un telaio, un
sellino, 2 ruote e una catena. Scopo dell'esercizio è di
scrivere un monitor storage per la gestione del magazzino
(un vettore di 16 interi). Ogni volta che un magazziere
riceve un carico di componenti dal formitori chiama la
funzione:*/
storage.add(components);
/*dove components è un vettore di 16 elementi, indica
quanti componenti di ogni tipo vengono aggiunti al
magazzino. Quando un operaio deve costruire un prodotto
chiama:*/
storage.get(components);
/*dove components è un vettore di 16 elementi: indica
quanti componenti di ogni tipo sono necessari per
costruire il prodotto richiesto. Ovviamente se manca
qualche componente occorre aspettare che i magazzinieri
ricevano e mettano nel magazzino le parti mancanti. Le
richieste degli operali devono essere soddisfatte in
ordine FIFO. Ci possono essere casi di Deadlock? e di
Starvation? perché?*/

/*Presupponendo che la prima riga delle matrici sono gli
identificativi dei componenti, e la seconda riga contiene
quanti di quel pezzo sono disponibili in magazzino.*/
int mag[2][16];
condition c;

void add(components)
{
    for (int i = 0; i < 16; i++)
        mag[1][i] += components[1][i];
    c.signal();
}

void get(components)
{
    int pronto = 0;
    while (!pronto)
    {
        pronto = 1;
        for (int i = 0; i < 16; i++)
            if (mag[1][i] < components[1][i])
            {
                pronto = false;
                c.wait();
                /*Se sono stato svegliato devo
                ricontrollare l'intera matrice perché nel
                frattempo un altro processo potrebbe aver
                prelevato dei componenti.*/
                break;
            }
    }

    for (int i = 0; i < 16; i++)
        mag[i] -= components[i];
}
