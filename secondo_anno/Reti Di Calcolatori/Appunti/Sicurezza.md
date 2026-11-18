[[UNIBO_ricky/secondo_anno/Reti Di Calcolatori/Appunti/Reti di calcolatori|← Reti di Calcolatori]]

Date: February 16, 2026
Created by: Riccardo Marchesini
Last updated time: March 2, 2026 10:22 AM

# Simmetria delle chiavi

## Simmetrica

Cifratura: trasformare testo in chiaro in un testo cifrato.

plaintext: $m$ →testo cifrato: $K_s (m)$ → $m = K_s(K_s(m))$. $K_s$ è la chiave simmetrica. Entrambi gli utenti hanno la stessa chiave di crittografia. 

## Cifrario di sostituzione

Impostare una tabella di traduzione, dove una lettera viene sostituita da un’altra seguendo un pattern predefinito.
Si può usare un pattern ciclico, dove ogni carattere viene tradotto usando un pattern diverso.

# Data Encryption Standard

USA 1993. Chiave simmetrica di 56 bit, usata per cifrare il testo in chiaro diviso in blocchi da 64 bit. **Catena di blocchi**: concatenarsi della casualità tra tutti i blocchi della sequenza. Viene usata la stessa funzione per tutti i blocchi ma con 16 diverse chiavi da 48 bit (vedi implementazione algebrica in [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Teoria/Sicurezza#Funzione DES|Funzione DES (Sistemi Operativi)]]). **3DES**: encripta 3 volte con 3 diverse chiavi. Non è noto se esiste una **backdoor**. Decrittazione di forza bruta impiega 1s con DES e 149 trilioni di anni con AES.

# Public key Cryptography

La chiave simmetrica dev’essere trasferita tra i due hosts. Tutti usano lo stesso algoritmo ma si usano due chiavi per host: una pubblica e una privata. Algoritmi usati: RSA e Fieldmann. 

![image.png](UNIBO_ricky/secondo_anno/Reti%20Di%20Calcolatori/Appunti/Sicurezza/image.png)

I messaggi sono parte dell’algoritmo di cifratura, per questo vengono aggiunti dei bit di padding che aumentano la dimensione del messaggio m, in modo da non rendere più la lunghezza del messaggio un punto debole dell’algoritmo.

## Aritmetica modulare

- non semplice invertibilità della funzione:
    - 10 mod 3 = 1
    - Se dico che il resto è 1 senza dire 10, la cosa si complica perché ci sono infiniti valori che posti in questo calcolo darebbero resto 1. Stessa cosa per una divisione possibile che dà resto 1.
- Fattorizzare numeri primi molto grandi. Dò il prodotto ma non dò i numeri primi che lo hanno generato, ed esistono solo 2 numeri primi che lo generano. Non si può arrivare tramite cicli, approssimazioni, tentativi perché richiede troppo calcolo.

## Come creare chiavi pubbliche/private

![image.png](UNIBO_ricky/secondo_anno/Reti%20Di%20Calcolatori/Appunti/Sicurezza/image%201.png)

$n$ è comune e ha la stessa dimensione in entrambe le chiavi, ma è troppo complicato da calcolare come detto prima, perché vanno trovati $p$ e $q$.

![image.png](UNIBO_ricky/secondo_anno/Reti%20Di%20Calcolatori/Appunti/Sicurezza/image%202.png)

La criptatura può essere fatta sia usando prima la chiave privata che prima la chiave pubblica, ottenendo lo stesso risultato. Un messaggio criptato con la chiave pubblica di Charlie può essere decriptato solo da Charlie, usando la sua chiave privata.

RSA è troppo costoso da calcolare sugli host, quindi si usano le chiavi simmetriche di solito, criptate e decriptate con RSA.

## Firma digitale

Il certificato contiene l'identità di E e la sua chiave pubblica; di questi viene fatto l'hash, il quale viene cifrato con la chiave privata della Certification Authority (CA) emittente.

- **CA Intermedie:** Se il certificato di E è firmato da una CA che a sua volta è stata certificata da una CA superiore (Root CA), allora sì, la frase è corretta perché intervengono entità diverse;
- **Root CA:** Se la CA che firma il certificato di E è l'autorità di massimo livello, essa firma con la propria chiave privata (self-signed) per chiudere la catena di fiducia.

![image.png](UNIBO_ricky/secondo_anno/Reti%20Di%20Calcolatori/Appunti/Sicurezza/image%203.png)

Il documento iniziale $K_B^+$ è criptato con $K_{CA}^-$, quindi serve per forza $K_{CA}^+$ per decriptarlo.

## Secure mail

![image.png](UNIBO_ricky/secondo_anno/Reti%20Di%20Calcolatori/Appunti/Sicurezza/image%204.png)

Alice verifica $K_B^+$ usando la chiave pubblica della CA di Bob. Bob trova dentro il messaggio ricevuto, $K_B^+(K_S)$ e $K_S(m)$. Alice e Bob sono sicuri di star parlando proprio tra di loro perché le chiavi pubbliche sono simmetriche. 

$K_A^-$ è criptato usando $K_A^+$ chiesta alla CA.

## VPN

mittente e destinatario in chiaro finché non raggiunge i server della VPN.

![image.png](UNIBO_ricky/secondo_anno/Reti%20Di%20Calcolatori/Appunti/Sicurezza/image%205.png)

verde: pacchetto originale

WEP: stesso problema di heil hitler, un pezzo dell’header è noto e scopre il metodo di criptazione. Il keystraem fa uno XOR tra la password e una stringa pseudo-casuale per ottenere un’altra stringa pseudo-casuale. Questa operazione è reversibile tramite forza bruta, soprattutto facendo un sacco di richieste di autenticazione ottenendo il keystream generato dalla vera password.

WPA è il successore (oggi WPA/2): il keystream non dipende direttamente dalla chiave ma si produce modificando la chiave nel tempo.