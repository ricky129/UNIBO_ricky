Date: February 16, 2026
Created by: Riccardo Marchesini
Last updated time: February 16, 2026 2:56 PM

# Classificazione delle reti

- PAN: connessione tra dispositivi in una stanza o di una scrivania, chiavi dell’auto (non macchina di merda);
- LAN: connessione dispositivi localmente in una stanza o edificio;
- MAN: connessione di aree urbane, Internet of Things;
- WAN: connessione di aree molto ampie, nazionali e internazionali, coperte da satelliti.

**Internet**: unione di queste reti.

# Servizi orientati alla connessione e non

## Connessione

- I pacchetti arrivano in ordine;
- ritrasmissione dei pacchetti persi;
- telefono, circuito virtuale.

## Non connessione

- I pacchetti possono seguire strade diverse, arrivare disordinati o non arrivare;
- comunicazione ordinaria.

---

Instradamento: tramite una tabella con i vari nodi e la latenza di ognuno (tabella di instradamento) trovo il percorso più veloce per inviare ogni pacchetto. La tabella può cambiare per ogni pacchetto.

Routing: protocollo implementato dai singoli nodi che decide che cosa scrivere nella tabella di instradamento.

**Traceroute** genera messaggi ICMP, Internet Control Message Protocol, è un protocollo di rete utilizzato per inviare messaggi di errore e di controllo. Traceroute aspetta un echo. Ogni volta che un pacchetto passa un router viene aumentato il **Time To Live**: un valore numerico che indica la durata di validità di un dato prima che venga scartato o aggiornato. 

**DHCP** usa le porte 67 per il server e il 68 per la porta del client. Il server riceve tutte le richieste fatte in broadcast dai client. Uno o più dei server DHCP risponderanno in unicast con una proposta di un indirizzo e DNS server, scegliendo il più veloce. 

---

## Gestione della perdita di pacchetti UDP da parte del DNS

- **Timeout e tentativi (retries)**: se un client non riceve una risposta entro un certo tempo, **presume che il pacchetto sia andato perso** e invia una nuova query;
- **Strategie di ritrasmissione**: il client può ritentare la stessa query verso il server originale o, per aumentare le probabilità di successo, **interrogare un diverso server DNS**;
- **Backoff esponenziale (Exponential backoff)**: per evitare di sovraccaricare la rete, i client spesso utilizzano il backoff esponenziale, dove il tempo tra un tentativo e l'altro **aumenta ad ogni fallimento**;
- **Impatto sulle prestazioni**: la perdita di un singolo pacchetto può portare a **ritardi significativi** nella connessione a un sito web o nell'avvio di un'applicazione, poiché l'intero processo è bloccato fino a quando il nome non viene risolto.

Perché il DNS usa l'UDP nonostante la potenziale perdita

- **Efficienza**: per la maggior parte delle query DNS, che sono piccole e veloci, l'**UDP è più efficiente** perché non ha l'overhead di stabilire e mantenere una connessione come fa il TCP;
- **Caching**: il DNS è **massicciamente memorizzato nella cache** (caching) a più livelli, quindi la stragrande maggioranza delle query viene risolta da una cache locale senza bisogno di una richiesta di rete. L'UDP è ideale per le poche volte in cui è effettivamente necessaria una nuova query;
- **Fallback al TCP**: se una risposta è troppo grande per stare in un singolo pacchetto UDP (oltre 512 byte per il DNS), il server risponderà con un **messaggio troncato** e un flag speciale. Il client quindi ritenta automaticamente la query utilizzando una **connessione TCP affidabile** per ottenere la risposta completa.

# IPv6 e tunneling IPv4

In IPv6 rimane il concetto di sottorete, indirizzo di rete e di hosts, ma gestiti in un modo un po’ diversi. Si può azzardare l’autogenerazione dell’indirizzo IPv6 a partire dall’indirizzo di rete, perché è improbabile che dentro la rete ci sia qualcuno che ha lo stesso.

Nuova struttura di dati che identifica in un pacchetto il “flusso di dati” a cui appartiene, ovvero il mittente e il destinatario. Sempre in IPv6 si può dare un valore di priorità a certi pacchetti. Per gestire la compatibilità tra host (schede di rete configurate con) IPv6 e IPv4, si può incapsulare il pacchetto IPv6 dentro pacchetti IPv4. Gli hosts di intermezzo tra isole IPv6 e il resto della rete IPv4 dovranno essere dual stack, ovvero avere entrambe le configurazioni.

![Per qualche motivo Rx sta parlando con sé stesso…](Primo%20modulo/image.png)

Per qualche motivo Rx sta parlando con sé stesso…

Tutto sommato, il livello Reti si occupa di interconnettere reti locali diverse.

# Livello trasporto

TCP è capace di gestire l’associazione tra la scheda di rete e le porte, mentre UDP offre un servizio connectionless. I pacchetti al livello trasporto si chiamano segmenti, e vanno da un socket all’altro. I **socket** associano indirizzo IPv4 e porta: questa combinazione permette di distinguere in maniera univoca le singole richieste all'interno della rete.

TCP:

- numerazione sequenziale dei segmenti;
- riordino;
- eliminazione duplicati;
- acknowledgment di livello trasporto, ovvero il segmento ha percorso la route correttamente;
- ritrasmissione con il RTT;
- gestione di congestione e di controllo di flusso;
- sliding window

### Congestione e flusso

**Sliding window**: manda pacchetto iniziale per settare il RTT. Aumenta la velocità in modo esponenziale durante la fase di **slow start** finché non se ne perde uno, per poi far ripartire la velocità da capo. Questo perché non possiamo prevedere il carico degli hosts intermedi. Prima di arrivare alla velocità in cui prima ho perso il pacchetto, non avanzo quadraticamente ma linearmente durante la fase di **congestion avoidance**.

Devo avere sempre un segmento fisso e continuo di bit confermati, se ne perdo alcuni nel mio segmento attuale, la mia finestra si blocca e non può più scorrere. Se un pacchetto non viene confermato ma vengono confermati tutti quelli dopo, di quello sbagliato scatta il timeout ⇒ c’è stata una congestione ma è stata risolta. Il server non può passare i dati all’applicazione perché sono incompleti. Se l’RTT sale più della dimensione del timeout vuol dire che il pacchetto è arrivo ma l’ack no. In ogni caso TCP ritrasmette quel pacchetto e tutti quelli successivi - se usa l’approccio **Cumulative Retransmit** piuttosto che **Selective Retransmit** -, perché i pacchetti successivi vengono cancellati dal buffer del ricevente visto che ne manca uno precedente - evita anche gli attacchi DOS-. Scarica il lavoro al client piuttosto che al server. 

Il **controllo di flusso** pone un limite massimo alla finestra di congestione TCP tale che la SW non sia mai maggiore del buffer di ricezione RB: SW ≤ SB. 

![image.png](Primo%20modulo/image%201.png)

# Livello applicazione

Primitive e protocolli per spedire e ricevere dati. Parla con i protocolli al livello 7, come SMTP, IMAP E HTTP.

**sharpless.[unibo.it](http://unibo.it)**: server email di unibo.it . I messaggi sono in chiaro e il prof usa ssh per connettersi alla sua macchina e telnet per mandare una mail con quel dominio, da fuori (per evitare di dover fare il login a una macchina già autorizzata). telnet usa la porta 25. Telnet utilizza la porta 23, progettata specificamente per le reti locali, mentre SSH viene eseguito per impostazione predefinita sulla porta 22. Telnet trasferisce i dati in testo normale mentre in SSH i dati vengono inviati in formato crittografato tramite un canale sicuro. Telnet è adatto per reti private. SSH è invece adatto per le reti pubbliche.

```bash
telnet <macchina> 25
HELO <dominio>
MAIL FROM <indirizzo_email>
RCPT TO <indirizzo_email>
DATA
From: <nome> <indirizzo_email>
To: <nome> <indirizzo_email>
Subject: <testo>
<testo>
.
QUIT

```

Usando il protocollo HTTP:

```python
import http.server
import socketserver

PORT = 8444

Handler = http.server.SimpleHTTPRequestHandler

httpd = socketserver.TCPServer(("", PORT), Handler)

print ("serving at port", PORT)
httpd.serve_forever()
```

---

# Sockets

`AF_INET` : al livello 3 mi affido a IPv4;

`SOCK_DGRAM` : sto usando i datagrammi → UDP.

`SOCK_STREAM` : sto usando i segmenti → TCP.

## TCP

Questo codice, a differenza di UDP, salva le richieste che non riescono subito a entrare nel buffer, e mette in cache le richieste uguali.

Ogni client si connette al `welcomingSocket()` con `clientSocket.connect((serverName, serverPort))` e riceve un `clientSocket()` corrispondente sul server. Il parametro di `listen()` definisce quanti thread usare per i vari clients. Il TCPclient non può essere fatto partire senza che il TCPServer sia stato fatto partire, non è così per UDP. Se apro due clients sulla stessa macchina, avrà la precedenza quello che ha aperto la connnessione prima: anche se non sta inviando messaggi, bloccherà il secondo dal poter inviare il suo. 

### Client
*(Script Python: [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/TCPsockets-ok/TCPclient1-ok.py|TCPclient1-ok.py]])*

```python
from socket import *

# Put server address here
serverName = "130.136.5.36"
serverPort = 12001

# Create a TCP socket
clientSocket = socket(AF_INET, SOCK_STREAM)

# Open TCP connection
clientSocket.connect((serverName, serverPort))

# Read input from the user
message = input('Inserire frase in minuscolo: ')

# Send the message to the server
clientSocket.send(message.encode())

# Receive the modified message from the server
modifiedMessage = clientSocket.recv(2048)

# Print the server's response
print(modifiedMessage.decode())

# Close the connection
clientSocket.close()
```

### Server
*(Script Python: [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/TCPsockets-ok/TCPserver1-ok.py|TCPserver1-ok.py]])*

```python
# Import socket module
from socket import * 

# Create a TCP server socket
# (AF_INET is used for IPv4 protocols)
# (SOCK_STREAM is used for TCP, NOT SOCK_DGRAM)
tcpServerSocket = socket(AF_INET, SOCK_STREAM)

# Assign a server port number
serverPort = 12001

# Bind the socket to the server address and server port (on local machine only)
tcpServerSocket.bind(("", serverPort))

# Start listening on the socket, queueing a maximum of 1 connection at a time
# (others will be refused if more than 1 connection comes in)
tcpServerSocket.listen(1)

# Print to indicate that the server is ready to receive client connections
print('The server is ready to receive')

# Loop to handle incoming connections
while True:
    # Accept a new client connection
    tcpConnectedClientSocket, addr = tcpServerSocket.accept()
    print('Received a client connection from:', addr)

    # Receive the request message from the client (using recv() for TCP)
    message = tcpConnectedClientSocket.recv(2048).decode()

    # Modify the message (convert to uppercase)
    modifiedMessage = message.upper()

    # Print the modified message to the server's console
    print(modifiedMessage)

    # Send the modified message back to the client (using send() for TCP)
    tcpConnectedClientSocket.send(modifiedMessage.encode())

    # Close the connection with the client after processing the message
    tcpConnectedClientSocket.close()
```

## UDP

Quando il buffer è pieno i pacchetti vengono droppati → richieste perse.

### Client
*(Script Python: [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/UDPsockets-ok/UDPclient1-ok.py|UDPclient1-ok.py]])*

```python
from socket import *

# Server address and port
serverName = "130.136.5.36"
serverPort = 12001

# Create a UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM)

try:
    # Get the message from the user
    message = input('Inserire frase in minuscolo: ')

    # Send the message to the server
    clientSocket.sendto(message.encode(), (serverName, serverPort))

    # Receive the modified message from the server
    modifiedMessage, serverAddress = clientSocket.recvfrom(2048)

    # Print the server's response
    print(f"Server response: {modifiedMessage.decode()}")

except Exception as e:
    print(f"Error occurred: {e}")

finally:
    # Close the socket
    clientSocket.close()
```

### Server
*(Script Python: [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/UDPsockets-ok/UDPserver1-ok.py|UDPserver1-ok.py]])*

```python
from socket import *

# Create a UDP server socket
# AF_INET is used for IPv4 protocols, and SOCK_DGRAM is used for UDP
serverSocket = socket(AF_INET, SOCK_DGRAM)

# Assign a server port number
serverPort = 12001

# Bind the socket to the server address and port
serverSocket.bind(("", serverPort))

# Server should be up and running, listening for incoming requests
print('The server is ready to receive')

while True:
    try:
        # Receive the request message from the client
        message, clientAddress = serverSocket.recvfrom(2048)
        
        # Print the client address (for debugging purposes)
        print("Received message from client:", clientAddress)

        # Modify the message (convert to uppercase)
        modifiedMessage = message.decode().upper()

        # Print the modified message (for debugging purposes)
        print(f"Modified message: {modifiedMessage}")

        # Send the modified message back to the client
        serverSocket.sendto(modifiedMessage.encode(), clientAddress)

    except Exception as e:
        print(f"Error occurred: {e}")
```

In questo codice, sulla macchina del server, ogni client ha 2KB di ram/buffer allocati, non 2KB in tutto. In più, ogni client scriverà su una porta diversa. 

# POP3 e IMAP

La prima versione di POP3, POP, eseguiva automaticamente la `delete` subito dopo la `retr`, per cui i messaggi potevano essere letti solo da un client. POP3 permette di scaricarli. IMAP tiene tutti i messaggi nel server, permette di gestire delle cartelle di mesaggi, e tiene lo stato dell’utente tra le sessioni.

# DNS

Top level domains: **com, org, edu**.

domini: i vari siti web…

Ci sono circa 14 DNS roots sparsi per il mondo.

## DNS records

`RP format: (name, value, type, ttl)`

`ttl` ****= time to live.

`type = A`, ovvero alias, ovvero descrive che quella entry è un indirizzo ip della risorsa definita nel `name`.

`type = NS`, ovvero nome del dominio come [unibo.it](http://unibo.it) . Nel campo valore ci sarà il DNS di quel dominio. Il valore può essere il nome del DNS di quel dominio, non l’indirizzo IP.

`type = CNAME`, vuol dire che il `name` è il nome alternativo, e il `value` è il nome originale della risorsa, come un alias.

`type = MX`, indicazione del mail server di quel dominio. Il `name` è il dominio e il `value` è il nome del mail server di quel dominio.

## DNS message

Ogni richiesta ha un id identificativo, in modo che il pacchetto UDP di risposta possa essere identificato dal client: sa la risposta che riceve, a quale domanda è collegata.

Un messaggio DNS può contenere più domande e più risposte.

Per inserire dei nuovi record serve un **DNS registrar**, entità internazionali che assegnano i nomi e li vanno a definire, come Aruba. 

# Port mapping

Campi della tabella: `port`, `IPv4 Dest`, `Port Dest LAN`, eventuale `port filtering`.

La `port` del router viene tradotta in `Pv4 Dest` ****e ****`Port Dest LAN`. `port filtering` può definire una specifica rete di provenienza dei pacchetti esterni, un particolare indirizzo ip, un particolare orario della giornata.

# Architettura P2P

## Multimedia

- **CBR**: (constant bit rate): video encoding rate fixed;
- **VBR:** (variable bit rate): video encoding rate changes as amount of spatial, temporal coding changes.
- **spatial coding example:** instead of sending N values of same color (all purple), send only two
values: color value (purple) and number of repeated values (N);
- **temporal coding example**: instead of sending complete frame at i+1, send only differences from frame i.

## DASH

**Dynamic Adaptive Streaming over HTTP.** Ogni chunk di video inviato è codificato a diverse bande → diverse qualità, un **manifest file** fornisce URLs per i diversi chunks. Il client può chiedere diversi chunk a diversi bitrates in base alla situazione attuale della rete.

## CDN

- enter deep: push CDN servers deep into many access networks:
    - close to users;
    - used by Akamai, 1700 locations;
    - bring home: smaller number (10’s) of larger clusters in;
- POPs near (but not within) access networks:
- used by Limelight.

## Slide e Lucidi ufficiali del corso (Prof. Bononi)

> [!info] Materiale didattico in PDF (Presentazione originale e Stampa)
> **Slide originali (a colori):**
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/LBononi_RdC_intro_reti2022Anew.pdf|LBononi_RdC_intro_reti2022Anew.pdf]] — Introduzione alle Reti (Parte A)
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/LBononi_RdC_intro_reti2022Bnew.pdf|LBononi_RdC_intro_reti2022Bnew.pdf]] — Introduzione alle Reti (Parte B)
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/LBononi_Slides3_2.pdf|LBononi_Slides3_2.pdf]] — Livello Applicazione e Trasporto
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/cap.3 - Sockets-concept.pdf|cap.3 - Sockets-concept.pdf]] — Programmazione Socket e architettura client/server
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/LBononi_Slides3_4.pdf|LBononi_Slides3_4.pdf]] — Controllo di flusso e congestione TCP
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/LBononi_Slides3_5.pdf|LBononi_Slides3_5.pdf]] — Livello di Rete, instradamento e IP
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/LBononi_Slides3_6.pdf|LBononi_Slides3_6.pdf]] — Livello Collegamento, framing e LAN
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/RDC-Wireless1.pdf|RDC-Wireless1.pdf]] — Reti Wireless e standard 802.11 (Parte 1)
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/originali/RDC-Wireless2.pdf|RDC-Wireless2.pdf]] — Reti Wireless e mobilità (Parte 2)
> 
> **Versioni per la stampa:**
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/LBononi_RdC_intro_reti2022Anew_print.pdf|LBononi_RdC_intro_reti2022Anew_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/LBononi_RdC_intro_reti2022Bnew_print.pdf|LBononi_RdC_intro_reti2022Bnew_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/LBononi_Slides3_2_print.pdf|LBononi_Slides3_2_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/cap.3 - Sockets-concept_print.pdf|cap.3 - Sockets-concept_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/LBononi_Slides3_4_print.pdf|LBononi_Slides3_4_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/LBononi_Slides3_5_print.pdf|LBononi_Slides3_5_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/LBononi_Slides3_6_print.pdf|LBononi_Slides3_6_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/RDC-Wireless1_print.pdf|RDC-Wireless1_print.pdf]]
> - [[UNIBO_ricky/secondo_anno/RetiDiCalcolatori/lucidi/RDC-Wireless2_print.pdf|RDC-Wireless2_print.pdf]]