[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 21, 2025
Created by: Riccardo Marchesini
Last updated time: February 11, 2026 10:03 AM

# HTTP/2

- compressione degli header (zip) -30%;
- ridurre la ripetizione degli header: header impliciti: se ho una richieta collegata alla precedente, non invio la parte ripetuta;

## HTTP3

Usa un protocollo chiamato QUIC, estensione di UDP ma più sicuro, per velocizzare il trasferimento delle informazioni. Non si basa su TCP/IP a differenza delle precedenti versioni (vedi livello di trasporto in [[Primo modulo|Reti di Calcolatori (Primo modulo)]]), ma mantiene retrocompatibilità.

# Cookies

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/HTTP/image.png)

Formato testuale, separato da punto e virgola (non CSV).

## Tipi di cookies

- **persistenti**: validità temporale, identificano sessioni di lavoro (login di applicazioni), possono non scadere mai;
- **sessione**: durata breve e sono usati per raggruppare operazioni in sessioni di lavoro, solitamente cancellati alla chiusura del browser.
- **terze parti**: appartengono a un dominio diverso da quello in cui si trova la pagina per cui i cookies sono caricati.

# Autenticazione

Autenticazione **session o token based**, con un id o un token.

## Header WWW-Authenticate

Il server riceve una richiesta non autorizzata, risponde con 401 e un header WWW-Authenticate per chiedere al client di autenticarsi. **Bearer** viene usato per token-based.

**Basic** manda le cred in base64, praticamente in chiaro. **Digest** manda la password crittografata con MD5, il server spedisce al client anche una stringa casuale che viene crittografata dal client insieme alla password. viaggia solo l’MD5 della password. L’operazione è ripetuta ad ogni richiesta per sicurezza. 

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/HTTP/image%201.png)

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/HTTP/image%202.png)

Il client manda la richiesta, il server risponde con un token appena generato (in questo caso con JWT), il server risponde con un header con dentro il token. stiamo usando lo schema Bearer perché sto facendo l’auth usando qualcosa che viene trasportato (il token).

## Token JWT

Payload: JSON che dice l’algoritmo e il tipo (JWT). la parte base64 contiene sub, name, iat (timestamp della generazione del token) e location. l’algoritmo di cifratura (dopo il .) contiene la chiave (che conosce solo il server).

# HTTP Caching

HTTP offre molti meccanismi di caching, utili per applicazioni RESTFUL. Due tipi principali:

- **Server-specified expiration**: header particolari per cui posso dire quando la cache scadrà;
- **Heuristic expiration**: non ci sono indicazioni, il middleware cerca di capire se la cache usata è più o meno valida. La scelta della policy è lasciata al browser.

La cache può scadere per colpa di **Cache-Control** o deciso dal server. Se Cache-Control specifica la direttiva must-revalidate, la risposta scaduta non può mai essere rispedita. In questo caso la cache deve riprendere la risorsa dall'origin server. Se questo non risponde, la cache manderà un codice 504 (Gateway time-out). 

Se Cache-Control specifica la direttiva no-cache, la richiesta deve essere fatta sempre all'origin server.

Esiste un’altra categoria di gruppi di headers che permette di fare richieste condizionali, che vengono fatte in base a delle condizioni e.g., se un file è stato modificato, ecc.