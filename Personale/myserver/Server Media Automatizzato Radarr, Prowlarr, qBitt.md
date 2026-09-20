## 1. Struttura delle Directory e Permessi

Per far funzionare gli **hardlinks** (spostamento istantaneo dei file senza occupare doppio spazio), è fondamentale usare un unico punto di montaggio `/data`.

**Struttura Creata:**

- `/mnt/media_drive/data/torrents` (Dove scarica qBittorrent)
- `/mnt/media_drive/data/media/movies` (Dove Radarr organizza i film per Jellyfin)

**Comando per i permessi (Fix per errore "Access Denied"):**

```bash
sudo chown -R 1000:1000 /mnt/media_drive/data
sudo chmod -R 775 /mnt/media_drive/data
```

---

## 2. qBittorrent e Gestione VPN

L'obiettivo è scaricare in sicurezza tramite AzireVPN e superare il blocco dei metadati.

### Configurazione Docker

qBittorrent deve avere accesso alla stessa cartella `/data` di Radarr.

- **Volume:** `/mnt/media_drive/data:/data`
- **Network:** Host (per facilitare il binding con l'interfaccia VPN).

### Configurazione Interna (GUI)

- **Download Path:** `/data/torrents` (NON `/downloads`).
- **Interfaccia di Rete:** `azirevpn-se-sto` (Vincola il traffico alla sola VPN).
- **Indirizzo IP:** `10.0.133.109` (IP interno del tunnel WireGuard).
- **Protocollo:** TCP e uTP (Fondamentale per il DHT).

### Bug Fix: "Downloading Metadata" bloccato (Script Port Forwarding)

AzireVPN cambia spesso la porta di ascolto, bloccando i nodi DHT. Abbiamo creato uno script per aggiornarla automaticamente.

**Script (`/home/myserver/update_port.sh`):**

Interroga le API di AzireVPN, ottiene una porta e la inietta nelle impostazioni di qBittorrent.

**Automazione (Crontab):**

```bash
@reboot sleep 30 && /bin/bash /home/myserver/update_port.sh > /home/myserver/port_update.log 2>&1
```

---

## (Gli Occhi)

Gestisce i siti Torrent (Indexers) e supera le protezioni anti-bot.

### Installazione FlareSolverr

Necessario per siti come **1337x** o **Il Corsaro Nero** protetti da Cloudflare.

```bash
docker run -d --name=flaresolverr --network host --restart unless-stopped ghcr.io/flaresolverr/flaresolverr:latest
```

### Configurazione Prowlarr

1. **Proxy:** Aggiungi FlareSolverr (`http://localhost:8191`).
    - **Tag:** Assegna il tag `flare`.
    - **Timeout:** Aumenta a **120 secondi** (Fix per timeout errori).
2. **Indexers:**
    - **Il Corsaro Nero:** Fondamentale per l'Italiano. Aggiungi tag `flare` se dà errori.
    - **1337x:** Usa mirror come `1337x.to` o `.st`. Aggiungi tag `flare`.
    - **LimeTorrents:** Backup internazionale.
3. **App Sync:** Collega Radarr (`http://localhost:7878`) con la API Key completa per sincronizzare i siti.

---

## 4. Radarr

Configurato per preferire l'italiano e rispettare il limite di 10GB.

### Custom Formats (Il segreto per l'Italiano)

Per far sì che Radarr scarichi i file italiani invece di quelli inglesi:

1. **Settings > Custom Formats:** Crea un formato "Italian-Multi".
2. **Regex:** `\b(ITA|ITALIAN|MULTI|DUAL|DL)\b` (Cerca queste parole nel titolo).
3. **Settings > Profiles:** Nel profilo `HD-1080p` (o Ultra-HD), assegna uno **Score** di **+1000** a questo formato.

### Limiti di Dimensione (Quality Settings)

Per evitare file enormi:

- **Settings > Quality:** Imposta il cursore **Max** a **5.5 GiB/h** per tutte le risoluzioni (Bluray-1080p, WebDL-1080p, ecc.).
- *Calcolo:* $10\text{ GB} / 1.8\text{ ore (durata media)} \approx 5.5\text{ GiB/h}$.

### Bug Fix: "Unknown is not wanted"

Molti file italiani del Corsaro Nero non hanno tag di risoluzione chiari.

- **Soluzione:** Nel Profilo (es. HD-1080p), spunta la casella **Unknown** e assicurati che anche questa abbia il limite di **5.5 GiB/h**.

### Gestione Upgrade

- **Upgrades Allowed:** Spuntato.
- **Upgrade Until:** `Bluray-1080p` (Evita che cerchi 4K inutilmente pesanti se trova un buon 1080p ITA).

---

## 5. Jellyfin

Legge i file finali e sfrutta la GPU.

### Configurazione Docker (`docker-compose.yaml`)

- **Volume:** `/mnt/media_drive/data/media:/media:rw` (Punta alla cartella organizzata da Radarr).
- **Hardware:**
    
    ```yaml
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
    ```
    

### Configurazione Libreria

- **Percorso:** `/media/movies`
- **Lingua Preferita:** Italian (per trame e locandine).

## Configurazione transcoding

- **H.264**: **Sì** (Supportato completamente).
- **HEVC**: **Sì** (Supportato).
- **HEVC 10-bit**: **Dipende**. La 1050 standard lo supporta, ma la variante *GTX 1050 3GB* lo decodifica in hardware, mentre la *1050 2GB* ha delle limitazioni e potrebbe fare fallback sulla CPU. Spuntalo: se vedi scatti sui file HDR, toglilo.
- **VC1 / VP8**: **Sì**.
- **VP9**: **Sì** (Solo file 8-bit).
- **AV1**: **NO** (La serie 10 non ha il supporto hardware per l'AV1. Lascialo spento).

### 2. Codifica Hardware (NVENC) — I limiti di transcodifica:

- **Abilita codifica in formato HEVC**: **NO** (Disabilitalo). La GTX 1050 fatica molto a codificare in HEVC in tempo reale per lo streaming web, ed è molto più stabile forzare Jellyfin a codificare l'output verso i client in H.264 standard.

### 3. Opzioni Avanzate e Mappatura Toni (HDR ➔ SDR)

- **Abilita mappatura dei toni hardware**: **Sì**.
- **Mappatura dei toni hardware VPP / CUDA**: **Sì** (Essenziale per vedere i film in 4K HDR senza colori sbiaditi sui display SDR).

> ⚠️ **Nota sui Limiti di Sessione (NVENC):** Di fabbrica, le schede consumer Nvidia come la 1050 hanno un blocco software imposto nei driver che limita a un massimo di **5 flussi di transcodifica simultanei**. Se hai molti utenti connessi che transcodificano insieme, le sessioni eccedenti falliranno.
> 

---

## Riepilogo Flusso di Lavoro (Automatico)

1. **Ricerca:** Radarr chiede a Prowlarr un film (es. "Spider-Man").
2. **Filtering:** Prowlarr usa FlareSolverr per cercare su *Il Corsaro Nero* e *1337x*.
3. **Selezione:** Radarr riceve i risultati. Sceglie quello che:
    - Contiene "ITA" o "MULTI" (+1000 punti).
    - Pesa meno di 10GB (Limiti Quality).
4. **Download:** Radarr invia il magnet link a qBittorrent (categoria `movies`).
5. **Rete:** qBittorrent, grazie allo script, ha la porta aperta sulla VPN e scarica i metadati veloce.
6. **Importazione:** A download finito, Radarr crea un Hardlink in `/data/media/movies`.
7. **Visione:** Jellyfin vede il nuovo file. Tu selezioni la traccia audio "Italiano" e ti godi il film.