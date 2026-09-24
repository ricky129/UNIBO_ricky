[[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: April 29, 2026
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: April 29, 2026 12:21 PM

2024-05-29

Il file A inizia nel blocco 05, dove saranno i primi contenuti. il blocco 05 punta al blocco 01 che contiene FF, il terminatore. Il file C ha quattro blocchi prima del terminatore. Per vedere di quali blocchi è composto un file guardare il blocco a cui punta nella tabella, andare a quella cella, e fare la stessa cosa finché non si incontra un terminatore. 0E non appartiene a nessuna catena. È anche un errore un blocco che punta a sé stesso.

g.2:

1. Con un controller senza DMA, il blocco viene letto in un buffer del controller e il processore deve copiare il contenuto del blocco, dal buffer all’area di memoria. Questo non cambia tra file e pagine. Tutto questo trasferimento dev’essere fatto parola per parola. La risposta è sì.
2. Perché un solo byte renderebbe il sale facilmente indovinabile, avendo poche combinazioni possibili.
3. Senza aumentare il time slice, i processi interattivi andrebbero in starvation.

2025-02-15

g1

Abbiamo una situazione stabile, quello che può cambiare è il tempo di p3 che ha priorità minima. P1 ha priorità massima e quindi non c’è niente da fare: quando è ready diventa immediatamente running. Se p3 partisse al tempo 0, terminerebbe al tempo 34. il periodo è 32 perché il tempo migliore è se partisse a 2, finirebbe comunque a 34.

2026-02-09

1 (vedi soluzione in C: [[UNIBO_ricky/secondo_anno/Sistemi Operativi/prove2/2026-02-09/1.c|1.c]])

guardare man sigque, che è una versione più elaborata del kill. manda a un processo un segnale con questa sigval, ovvero una union o un intero o un puntatore. per trasferire 8 caratteri in un campo del genere, in un sistema 64 bit, si ha un puntatore a 64 bit. in 64 bit ci sono 8 caratteri da 8 bit, fare un’altra union dove si mettono 8 caratteri e li si legge con un puntatore.