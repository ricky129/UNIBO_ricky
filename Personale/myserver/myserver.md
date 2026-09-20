[Specifiche](Specifiche.md)

# TODO

- [x]  backup del laptop
- [ ]  VMs accedibili dal laptop (remoto ma stesso network)
- [ ]  backup raid1 ad hdd esterno
- [ ]  conversione share smb a nfs
- [x]  una volta configurato wake-on-lan
    - [x]  spostare server e switch sotto la scrivania
    - [ ]  impostare che si accende da solo alle 3 e si spegne alle 5 e nel frattempo runna le sue routines
- [x]  aggiungere lshw, lsblk e lspci a questo notion

# Networking

## Wireless

### Internet

|  | **Server** | **Laptop** | **Xbox** |
| --- | --- | --- | --- |
| **Average Download Speed** (Mbit/s) | 129.203 | 146.565 | 127.8 |
| **Average Upload Speed** (Mbit/s) | 47.188 | 39.318 | 10 |
| **Latency** (ms) | 24.630 | 28.922 | 49.4 |

### Interconnectivity

- **Server-laptop**:
    
    Average Bitrate over 10 tests: **283.01** Mbits/sec
    Total Retransmissions: **1** (Average per test: .10)
    
- **Laptop-server**:
    
    Average Bitrate over 10 tests: **185.29** Mbits/sec
    Total Retransmissions: **23** (Average per test: 2.30)
    

## Switch

### Internet

|  | **Server** | **Laptop** | **Xbox** |
| --- | --- | --- | --- |
| **Average Download Speed** (Mbit/s) | 147.841 | 121.96 |  |
| **Average Upload Speed** (Mbit/s) | 50.866 | 39.737 |  |
| **Latency** (ms) | 18.366 | 27.76 |  |

### Interconnectivity

- **Server→laptop**:
    
    Average Bitrate over 10 tests: **936.33** Mbits/sec
    Total Retransmissions: **0** (Average per test: 0)
    
- **Laptop→server**:
    
    Average Bitrate over 10 tests: **941.09** Mbits/sec
    Total Retransmissions: **0** (Average per test: 0)
    

---

[Setup Backuppc](Setup%20Backuppc.md)

[qBitTorrent and AzireVPN with Wireguard](qBitTorrent%20and%20AzireVPN%20with%20Wireguard.md)

[Server Media Automatizzato: Radarr, Prowlarr, qBittorrent, Jellyfin](Server%20Media%20Automatizzato%20Radarr%2C%20Prowlarr%2C%20qBitt.md)

[Creazione Clean RAID 5 LVM (3 Dischi)](Creazione%20Clean%20RAID%205%20LVM%20%283%20Dischi%29.md)

[Protocollo di Debugging: Connettività Docker e JVM](Protocollo%20di%20Debugging%20Connettivit%C3%A0%20Docker%20e%20JVM.md)

[Guida all'Ottimizzazione Disk I/O per qBittorrent](Guida%20all%27Ottimizzazione%20Disk%20I%20O%20per%20qBittorrent.md)