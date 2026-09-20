Questa guida delinea il protocollo di configurazione avanzata per **qBittorrent (v4.6+ / libtorrent 2.0+)** operante su un sistema Linux con array **LVM RAID 5**. L'obiettivo è minimizzare il carico sui dischi, ridurre l'usura meccanica degli HDD e massimizzare l'uso della RAM (16 GB) come buffer di scrittura.

---

### 1. Configurazione della Cache e Memoria (Sezione Avanzate)

Nelle versioni basate su libtorrent 2.0, la gestione della cache è delegata alla memoria fisica allocata globalmente.

- **Physical memory (RAM) usage limit**: Impostare a **4096 MiB**. Questo crea un "polmone" di 4 GB che assorbe i picchi di download prima che le testine debbano scrivere fisicamente;
- **Disk IO write mode**: Impostare su **Disable OS cache** (Direct I/O).
    
    > *Perché:* Evita che il kernel Linux duplichi i dati in RAM (nella Page Cache), permettendo a qBittorrent di gestire direttamente il flusso verso il RAID 5, riducendo drasticamente i processi `kworker` e `jbd2`;
    > 
- **Disk IO read mode**: Impostare su **Enable OS cache**.
    
    > *Perché:* Per il seeding, è preferibile che il kernel mantenga in RAM i pezzi di file più richiesti, evitando di far girare i dischi inutilmente.
    > 

---

### 2. Ottimizzazione del Throughput Meccanico

Il RAID 5 soffre nelle scritture casuali a causa del calcolo della parità. Dobbiamo rendere le scritture il più "sequenziali" possibile.

- **Asynchronous I/O threads**: Impostare a **20**. Aumenta la capacità del software di inviare richieste multiple al controller SATA;
- **Disk queue size**: Impostare a **4096 KiB**. Aumenta la dimensione della coda di attesa, permettendo al sistema di riordinare le operazioni di scrittura per renderle più efficienti;
- **Outstanding memory when checking torrents**: Impostare a **256 MiB**. Evita che il controllo dell'integrità (hashing) saturi il bus I/O bloccando i download attivi.

---

### 3. Gestione dei Buffer di Rete

Un buffer di rete ben dimensionato evita micro-interruzioni che causano picchi di carico improvvisi sul disco.

- **Send buffer watermark**: **8192 KiB**;
- **Send buffer low watermark**: **2048 KiB**;
- **Send buffer watermark factor**: **150%**;
- **Socket send buffer size**: **1024 KiB**;
- **Socket receive buffer size**: **1024 KiB**.

---

### 4. Impostazioni di Sistema (OS Host)

Affinché qBittorrent possa scaricare a piena velocità senza mandare il sistema in "I/O Wait", è necessario che il kernel Ubuntu 25.10 sia istruito a gestire i dati "sporchi" (non ancora scritti) in modo meno aggressivo.

Eseguire o aggiungere a `/etc/sysctl.conf`:

- `vm.dirty_ratio = 40`: Permette di accumulare molti dati in RAM prima di bloccare le applicazioni;
- `vm.dirty_background_ratio = 5`: Inizia a scrivere sui dischi in background molto presto, mantenendo il flusso costante;
- `vm.dirty_expire_centisecs = 3000`: Consente ai dati di restare in RAM fino a 30 secondi per essere raggruppati in un'unica scrittura sequenziale.

---

### 5. Strategia di Download per la Salute degli HDD

- **Pre-allocate all files**: **Abilitare**.
    
    > *Vantaggio:* Evita la frammentazione del filesystem ext4 e riduce il lavoro del thread `ext4-rsv-conversion` visto nei tuoi log;
    > 
- **Stop seeding when ratio reaches**: Se il Diskload rimane alto, impostare un limite (es. 2.0) per evitare che troppe letture simultanee degradino le prestazioni di scrittura.

### Protocollo di verifica

Dopo l'applicazione:

1. Riavviare il container: `docker restart qbittorrent`;
2. Monitorare il carico: `sudo iotop -o`;
3. Verificare lo stato dei dischi: `sudo hdparm -C /dev/sd[a-c]`.

Il valore di **Diskload** dovrebbe ora oscillare stabilmente sotto il 50%, anche con download multi-connessione attivi.