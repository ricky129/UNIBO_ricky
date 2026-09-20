### Fase 1: Validazione Infrastruttura Host

Prima di analizzare il container, è necessario accertarsi che l'host disponga delle rotte necessarie per inoltrare il traffico della rete virtuale Docker verso l'interfaccia di uscita (fisica o VPN).

1. **Verifica dell'IP Forwarding**: Il kernel deve permettere il passaggio di pacchetti tra le interfacce. Verificare tramite `sysctl net.ipv4.ip_forward`. Il valore deve essere **1**;
2. **Verifica Regole UFW (Firewall)**: Docker gestisce autonomamente le catene di `iptables`, ma UFW può bloccare il traffico DNS (porta 53) o le risposte HTTP. Autorizzare esplicitamente la sottorete Docker (solitamente `172.16.0.0/12`) tramite `sudo ufw allow from 172.16.0.0/12 to any`;
3. **Stato della VPN**: Se è attiva una VPN (WireGuard), verificare che l'interfaccia (es. `wg0`) non abbia un MTU superiore a quello del bridge Docker. Un disallineamento dell'MTU causa lo scarto silenzioso di pacchetti TCP grandi.

---

### Fase 2: Diagnostica OS del Container

L'obiettivo è determinare se il problema risieda nella rete virtuale di Docker o esclusivamente nell'applicazione.

- **Risoluzione DNS di Sistema**: Eseguire `docker exec <container_name> getent hosts <api.example.com>`. Se restituisce un indirizzo IP, il DNS a livello di sistema operativo funziona;
- **Ispezione dei Risolutori**: Verificare il file `/etc/resolv.conf` interno al container. Docker mappa solitamente un resolver interno a `127.0.0.11`. Se questo fallisce, forzare server DNS esterni (es. `8.8.8.8`) nel file `docker-compose.yaml` tramite la direttiva `dns`;
- **Test Connettività Raw**: Verificare la raggiungibilità IP con `ping -c 4 8.8.8.8`. Se il ping funziona ma la risoluzione hostname fallisce, il problema è circoscritto al servizio DNS.

---

### Fase 3: Debugging Specifico JVM (Java)

Java implementa una propria gestione della risoluzione DNS e dello stack di rete che può differire dal comportamento dell'OS ospitante.

1. **Mancata Risoluzione (UnresolvedAddressException)**: Spesso causata dal tentativo di Java di utilizzare IPv6 su reti che supportano solo IPv4 (come molti tunnel VPN). Forza l'uso di IPv4 tramite le flag:
    - `Djava.net.preferIPv4Stack=true`;
    - `Djava.net.preferIPv4Addresses=true`;
2. **Connessione Rifiutata (ConnectException)**: Indica che l'indirizzo è risolto, ma il pacchetto non raggiunge la destinazione o riceve un reset (RST). Verificare la presenza di proxy aziendali o blocchi sulla porta 443;
3. **Cache DNS**: La JVM mantiene una cache infinita dei DNS risolti correttamente. In ambienti dinamici, è opportuno limitare il TTL (Time To Live) tramite la proprietà `networkaddress.cache.ttl`.

---

### Fase 4: Validazione dello Stato di Salute (Healthcheck)

Un container segnalato come `unhealthy` può essere riavviato forzatamente o isolato dall'orchestratore, anche se l'applicazione è funzionante.

- **Dipendenze Strumentali**: Verificare se il comando specificato nel `healthcheck` (es. `curl`) è effettivamente presente nell'immagine. Se l'immagine è basata su versioni "slim" o "alpine", utilizzare `wget` o un comando interno (`java -cp ...`);
- **Percorsi e Porte**: Assicurarsi che l'endpoint di healthcheck (es. `/api/health`) sia esposto sulla porta corretta all'interno del container (`localhost`), non sulla porta mappata all'esterno dell'host.

---

### Sintesi Comandi di Emergenza

| **Sintomo** | **Comando di Verifica** |
| --- | --- |
| **DNS Fallito** | `docker exec <id> nslookup google.com` |
| **Java Network Error** | `docker logs |
| **Blocco Firewall** | `sudo tail -f /var/log/ufw.log` |
| **MTU Issue** | `ip addr show |

Seguendo questo schema gerarchico (Host > OS Container > JVM), è possibile isolare se il bug risieda nella configurazione di rete dell'infrastruttura o nei parametri di runtime dell'applicazione.