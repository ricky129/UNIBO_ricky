### Architettura e Storage (RAID 1)

Per garantire la ridondanza dei dati, il sistema utilizza i bind mount di Docker per mappare le cartelle del container direttamente sul volume RAID 1 montato sul server Ubuntu.

1. Creazione delle directory sul RAID (`/mnt/media_drive`):
    - `sudo mkdir -p /mnt/media_drive/backuppc_data`;
    - `sudo mkdir -p /mnt/media_drive/backuppc_etc`;
    - `sudo mkdir -p /mnt/media_drive/backuppc_home`.
2. Configurazione del `docker-compose.yaml`:
    - Utilizzo di `network_mode: host` per permettere al container di intercettare il traffico mDNS (Multicast DNS) della rete locale;
    - Mappatura dei percorsi assoluti del RAID verso le directory interne del container (`/etc/backuppc`, `/home/backuppc`, `/data/backuppc`);
    - Iniezione di un file `lighttpd.conf` personalizzato per spostare l'interfaccia web sulla porta **8000** ed evitare conflitti con la porta 8080 predefinita.

### Configurazione del Web Server (Lighttpd)

Il server web interno al container deve essere configurato con attenzione per evitare crash dovuti a direttive duplicate.

- `server.port = 8000`: definisce la porta di ascolto del servizio;
- `# auth.backend = "htpasswd"`: questa riga deve essere commentata nel file principale poiché viene inclusa automaticamente tramite il file `auth.conf`;
- `include "auth.conf"`: deve essere presente una sola volta per caricare correttamente i parametri di autenticazione.

### Risoluzione dei nomi mDNS (Avahi)

Per raggiungere il laptop (`omarchy.local`) senza un IP statico, è stata implementata la risoluzione mDNS su entrambi i dispositivi.

1. **Server Ubuntu:** attivazione di `MulticastDNS=yes` in `/etc/systemd/resolved.conf` e configurazione di `/etc/nsswitch.conf` inserendo `mdns_minimal [NOTFOUND=return]` prima di `resolve` e `dns`.
2. **Laptop Arch Linux:** installazione di `avahi` e `nss-mdns`. Avvio del demone con `sudo systemctl enable --now avahi-daemon`.
3. **Risoluzione conflitti:** se Avahi rileva conflitti di nome (es. `omarchy-3.local`), è necessario riavviare il demone o il router per pulire la cache e permettere al laptop di registrarsi nuovamente come `omarchy.local`.

### Sicurezza e Autenticazione SSH

La comunicazione sicura avviene tramite SSH con autenticazione a chiavi pubbliche tra l'utente `backuppc` del container e l'utente `ricky` del laptop.

1. **Permessi critici:** SSH richiede che le chiavi private siano inaccessibili ad altri utenti. Sul server, i permessi devono essere impostati come segue:
    - `chmod 700 /home/backuppc/.ssh`;
    - `chmod 600 /home/backuppc/.ssh/id_rsa`.
2. **Configurazione Sudoers:** sul laptop, è fondamentale permettere all'utente ricky di eseguire rsync come root senza inserire la password. Nel file `/etc/sudoers` (tramite `visudo`):
    - `ricky ALL=(ALL) NOPASSWD: /usr/bin/rsync`.
3. **Firewall (UFW):** sul laptop, è necessario aprire le porte per SSH e mDNS limitando l'accesso all'IP del server:
    - `sudo ufw allow from 192.168.1.252 to any port 22 proto tcp`;
    - `sudo ufw allow 5353/udp`.

### Configurazione di BackupPC (Interfaccia Web)

All'interno della dashboard di BackupPC, l'host `omarchy.local` deve essere configurato per ignorare i controlli legacy e utilizzare il tunnel SSH ottimizzato.

1. **Edit Hosts:** impostare la colonna `dhcp` su **0**. Questo istruisce BackupPC a fidarsi della risoluzione mDNS del sistema operativo invece di cercare l'host tramite NetBIOS.
2. **Xfer Settings:**
    - `PingCmd`: deve essere lasciato vuoto. Questo evita che il backup fallisca se il laptop non risponde ai pacchetti ICMP per motivi di risparmio energetico;
    - `RsyncSshArgs`: impostare `$sshPath -4 -l ricky` per forzare la connessione IPv4 verso l'utente corretto.
3. **Rsync Settings:**
    - `RsyncShareName`: impostare `/`;
    - `RsyncClientPath`: impostare `sudo /usr/bin/rsync`.

## SSH keygen

Ecco l'esatta sequenza di comandi che devi eseguire, assicurandoti di partire dal prompt del container (**`myserver:~$`**):

1. Entra nel container: **`docker exec -it backuppc /bin/bash`**
2. Se non sei già l'utente backuppc, diventalo: **`su - backuppc`** (se l'ambiente del container lo richiede).
3. **Assicurati che l'utente backuppc abbia una sua chiave generata.** Se non l'hai già creata in precedenza, esegui: **`ssh-keygen -t ed25519`** *(Premi semplicemente "Invio" a tutte le richieste per accettare i percorsi predefiniti e lasciare vuota la passphrase, altrimenti BackupPC rimarrebbe comunque bloccato).*
4. **Invia la chiave dal container a fanta:** **`ssh-copy-id ricky@fanta.local`** *(Inserisci la password dell'utente ricky quando richiesto).*

### Verifica e Avvio

La configurazione può essere testata con successo dal server tramite il comando:
`docker exec -u backuppc -it backuppc ssh -4 -o StrictHostKeyChecking=no ricky@omarchy.local "sudo rsync --version"`.

Se il comando restituisce le informazioni sulla versione di rsync senza richiedere password, il sistema è pronto per il primo backup completo.