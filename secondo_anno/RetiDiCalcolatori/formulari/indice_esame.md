# Indice Generale: 📚 Reti di Calcolatori - Pacchetti Slide d'Esame

**Exported:** June 20, 2026 | **Course:** Reti di Calcolatori (Prof. Bononi) | **Status:** Ready for Print

---

## 📘 Reti di Calcolatori - introduzione (oppure "Reti di calcolatori - Intro")

*   **Argomenti contenuti:** Concetti base delle reti a commutazione di pacchetto e di circuito, servizi orientati alla connessione e non orientati alla connessione.
*   **Architettura e protocolli:** Struttura a livelli (Internet Stack e ISO/OSI), incapsulamento, indirizzamento IP e porte, e introduzione concettuale ai Socket TCP (con relative fasi di apertura connessione e scambio dati).

---

## 📙 Chapter 2 Application Layer

*   **Argomenti contenuti:** Principi delle applicazioni di rete, Web e protocollo HTTP (incluso il meccanismo di "Conditional GET").
*   **Servizi specifici:** Posta elettronica (SMTP, POP3, IMAP), sistema DNS per la risoluzione dei nomi a dominio, architetture P2P (es. BitTorrent).
*   **Multimedia e programmazione:** Video streaming e Content Distribution Networks (CDNs, come Netflix o YouTube), e programmazione Socket lato client/server con UDP e TCP.

---

## 📕 Chapter 4 Network Layer: The Data Plane

*   **Argomenti contenuti:** Funzionamento interno di un router (porte di input/output, switching fabric).
*   **Protocollo IP:** Formato del datagramma, frammentazione, indirizzamento IPv4, tabelle di forwarding, Network Address Translation (NAT) e transizione a IPv6.
*   **Inoltro Generalizzato e SDN:** Tabelle di flusso OpenFlow e paradigma "match-plus-action".

---

## 📗 Chapter 5 Network Layer: The Control Plane

*   **Argomenti contenuti:** Algoritmi di routing tradizionali e costruzione delle tabelle di instradamento (Link State, Distance Vector).
*   **Protocolli di Routing:** Instradamento intra-AS (OSPF) ed extra-AS tra ISP (BGP).
*   **SDN e Gestione Rete:** Controller SDN (OpenFlow), messaggistica di controllo ICMP e gestione della rete tramite protocollo SNMP.

---

## 🔒 Chapter 8 Security (o "Chapter 8: Network Security")

*   **Argomenti contenuti:** Principi di crittografia (chiavi simmetriche e asimmetriche/pubbliche RSA).
*   **Integrità e Autenticazione:** Firme digitali, integrità dei messaggi e Certification Authorities (CA) per i certificati.
*   **Sicurezza applicata ai livelli:** Sicurezza delle e-mail (garanzie di secrecy e non ripudiabilità), messa in sicurezza delle connessioni TCP tramite SSL, sicurezza a Livello Rete con IPsec (protocolli ESP e AH), e sicurezza nelle LAN wireless (EAP, RADIUS, 802.11i).
*   **Sicurezza operativa:** Firewall e Intrusion Detection Systems (IDS) per bloccare pacchetti indesiderati.

---

## 📡 Wireless Systems (1) – Physical Systems, Signals and Wireless Systems’ Design

*   **Argomenti contenuti:** Basi del livello fisico wireless, proprietà della radiofrequenza (RF).
*   **Segnali e antenne:** Propagazione dell'energia elettromagnetica, coperture radio, calcolo dell'attenuazione del segnale e utilizzo delle antenne per la conversione del segnale AC in RF.

---

## 📶 Wireless Systems (2) – Physical Spectrum, Logical Channels, Digital Modulation

*   **Argomenti contenuti:** Mappatura dello spettro elettromagnetico, canali logici e modulazioni digitali.
*   **Tecnologie trasmissive:** Sistemi a banda stretta (Narrowband) e tecnologie Spread Spectrum per l'affidabilità (Frequency Hopping - FHSS e Direct Sequence - DSSS con chipping code).
*   **Architetture Wireless:** Tassonomia delle reti (WPAN, WLAN, WMAN, WWAN), reti "Ad Hoc" (P2P decentralizzato) e reti "Infrastructure" (basate su Access Point, con gestione del Roaming e integrazione verso le dorsali cablate Ethernet).
