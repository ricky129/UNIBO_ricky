[[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: April 16, 2026
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: April 16, 2026 4:26 PM

# Funzione DES

one way function. Riesce a fare sia crypt che decrypt dallo stesso lato (vedi [[UNIBO_ricky/secondo_anno/Reti Di Calcolatori/Appunti/Sicurezza#Data Encryption Standard|Data Encryption Standard in Reti di Calcolatori]]).

Messaggio diviso in $L_0$ e $R_0$. Si calcola:

$$
L_i = R_{i-1}; R_i=XOR(L_{i-1}, OWF(k, R_{i-1}))
$$

Si inverte facendo $R_i = L_i \space \text{XOR}\space x$ e stessa cosa viceversa, per 16 volte per ottenere il messaggio originale/criptato.