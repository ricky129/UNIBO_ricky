**Obiettivo:** Creare un volume RAID 5 da 1.8 TB usando 3 dischi fisici da 1 TB ciascuno.

**Prerequisiti:** I dischi non contengono dati importanti (verranno formattati).

### 1. Preparazione dell'Ambiente

Prima di toccare i dischi, fermiamo tutto ciò che potrebbe interferire.

1. **Ferma i Container Docker:**Bash
    
    `cd ~/docker && docker compose stop`
    
2. **Smonta il vecchio volume:**Bash
    
    `sudo umount /mnt/media_drive`
    
3. **Disattiva il Volume Logico (facoltativo ma sicuro):**Bash
    
    `sudo lvchange -an raid1vg0/raid5lv`
    

---

### 2. Gestione dei Dischi Fisici (PV e VG)

Assicuriamoci che LVM veda tutti e tre i dischi e che siano nello stesso "contenitore".

1. **Identifica il nuovo disco** (es. `/dev/sdX` o disco USB):Bash
    
    `lsblk`
    
2. **Inizializza il nuovo disco come Physical Volume (PV):**Bash
    
    `sudo pvcreate /dev/sdX`
    
    *(Sostituisci `/dev/sdX` con il device corretto, es. `/dev/sdc`)*
    
3. **Aggiungi il nuovo disco al Gruppo di Volumi (VG) esistente:**Bash
    
    `sudo vgextend raid1vg0 /dev/sdX`
    
4. **Verifica che il VG veda 3 dischi e circa 2.7 TB totali:**Bash
    
    `sudo vgs`
    

---

### 3. Creazione del RAID 5 (Il passaggio cruciale)

Qui evitiamo l'errore di "conversione" e "spazio insufficiente". Rimuoviamo il vecchio volume logico e ne creiamo uno nuovo, nativo RAID 5.

1. **Rimuovi il vecchio Volume Logico (LV):**Bash
    
    ⚠️ *Questo cancella i dati sul volume.*
    
    `sudo lvremove /dev/raid1vg0/raid5lv`
    
2. **Crea il nuovo Volume RAID 5:**Bash
    
    Questo comando dice a LVM di usare il 100% dello spazio libero, usando il tipo RAID 5 e distribuendo i dati su 2 strisce (+1 di parità = 3 dischi).
    
    `sudo lvcreate --type raid5 --stripes 2 -l 100%FREE -n raid5lv raid1vg0`
    
    *Nota: Se ricevi avvisi sul "Wiping signature", rispondi **Yes**.*
    

---

### 4. Formattazione e Ottimizzazione

Ora che il "contenitore" logico è pronto (e della dimensione giusta di 1.8 TB), creiamo il filesystem.

1. **Crea il filesystem Ext4:**Bash
    
    `sudo mkfs.ext4 -F /dev/raid1vg0/raid5lv`
    
2. **Riduci lo spazio riservato a root (Opzionale ma consigliato):**Bash
    
    Di default Linux riserva il 5% (90GB). Per un disco media, l'1% è sufficiente.
    
    `sudo tune2fs -m 1 /dev/raid1vg0/raid5lv`
    
3. **Ottieni il nuovo UUID (Fondamentale per il riavvio):**Bash
    
    `sudo blkid /dev/mapper/raid1vg0-raid5lv`
    
    *Copia la stringa UUID (es. `4d0df17f...`).*
    

---

### 5. Montaggio Persistente

Aggiorniamo il sistema per montare il nuovo disco automaticamente.

1. **Modifica fstab:**Bash
    
    `sudo nvim /etc/fstab`
    
    *Aggiorna la riga referente a `/mnt/media_drive` con il NUOVO UUID copiato sopra.*
    
2. **Ricarica systemd e monta:**Bash
    
    `sudo systemctl daemon-reload
    sudo mount -a`
    
3. **Verifica finale:**Bash
    
    `df -h /mnt/media_drive`
    
    *Dovresti vedere **Size: 1.8T**.*
    

---

### 6. Ripristino Struttura Dati

Ricreiamo le cartelle per le tue applicazioni (Radarr, Sonarr, etc) con i permessi corretti.

1. **Crea le directory:**Bash
    
    `sudo mkdir -p /mnt/media_drive/data/{media/movies,media/tv,torrents/movies,torrents/tv}
    sudo mkdir -p /mnt/media_drive/{backuppc_etc,backuppc_home,backuppc_data}`
    
2. **Assegna i permessi (UID 1000):**Bash
    
    `sudo chown -R 1000:1000 /mnt/media_drive
    sudo chmod -R 775 /mnt/media_drive`
    

---

### 7. Accelerazione Sincronizzazione (Turbo Mode)

Il RAID 5 appena creato inizierà una sincronizzazione in background. Per non aspettare giorni:

1. **Aumenta i limiti di velocità del kernel:**Bash
    
    `sudo sysctl -w dev.raid.speed_limit_min=50000
    sudo sysctl -w dev.raid.speed_limit_max=200000`
    
2. **Monitora il progresso:**Bash
    
    `watch sudo lvs -a -o name,copy_percent,devices raid1vg0`
    

Fatto questo, puoi riavviare i container Docker con `docker compose up -d` e il sistema sarà pulito, performante e senza errori di geometria.