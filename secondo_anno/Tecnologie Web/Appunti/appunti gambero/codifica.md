[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

- ASCII
- ISO/IEC

Digitalizzazione di dati non numerici codificandoli in cifre, per fare questo si procede in maniera divide-et-impera: parto dal dato complesso fino ad arrivare all’entità atomica che lo può rappresentare.

Le entità atomiche che vedremo:

- Carattere (testo)
- Pixel (immagini)

# I set di caratteri

La globalizzazione di Internet ha introdotto il problema dell’inserimento di diverse **codifiche** per l’interpretazione di diversi **alfabeti** di migliaia di lingue nel mondo.

I protocolli dello stack TCP/IP trattano byte interpretati da applicazioni e sono scritti in standard US-ASCII.

Il **problema** di interpretazione si pone per il **contenuto** **trasportato** dai protocolli in quanto il criterio di **associazione carattere-blocco** di bit deve essere **non ambiguo** e comprensibili da entrambi i lati della connessione.

Quindi a questo punto risulta necessario tracciare delle linee guida che possano rappresentare il testo tramite una rappresentazione digitale. Quindi è necessario conoscere:

- Spazio di rappresentazione: spazio riservato per la codifica
- Creazione di uno standard di mapping carattere-bits

## I caratteri

L’inglese utilizza l’alfabeto latino base, senza utilizzo di accenti, umlaut ecc.

In alfabeti diversi si utilizzano caratteri con particolarità diverse:

- Derivazione greca: distinzione tra minuscole e maiuscole.
- Derivazione latina: in aggiunta si sono inventati segni particolari sulle lettere per soddisfare le esigenze delle varie lingue (accenti, segni diacritici).
- Ebraico: vocali sono modificatori grafici della forma delle consonanti.
- Arabo: vicinanza di lettere diverse provoca un cambiamento nella forma delle lettere stesse.
- Cinese: creazione di nuovi caratteri come composizione di altri caratteri esistenti.

Alcuni alfabeti associano ai caratteri ruoli diversi, in alcuni alfabeti lettere normali e lettere decorate hanno significato e suono differenti ad esempio:

- E ed È in italiano sono la stessa lettera
- A ed Å in danese non sono la stessa lettera
- P negli alfabeti di derivazione greca non ha lo stesso suono di quelli di dervazione latina
- La forma può essere diver sa sia per via dell’alfabeto che per i font utilizzati.

## Lo spazio di rappresentazione

La digitalizzazione dei caratteri implica l’identificazione di un insieme di valori numerici che possano soddisfare tutti i possibili caratteri dell’alfabeto da codificare. Questa associazione può essere canonica o arbitraria.

**Regole di rappresentazione**:

- **Ordine**: i valori numerici devono seguire l’ordine alfabetico conosciuto
- **Contiguità**: ogni valore numerico compreso tra il più alto e il più basso è associato ad un carattere. è possibile evitare buchi nella codifica?
    - Codici liberi: codici non associati a nessun carattere. La loro presenza in un flusso di dati potrebbe contenere un errore.
- **Raggruppamento** logico del codice di facile riconoscibilità
- **Shift**: codice noto e riservato per cambiare mappa di codifica.
- **Codici di controllo**: associati al contesto da cui proviene es. trasmissione dati.

# Le codifiche

## Baudot

Codifica utilizzata nelle telesscrivente

Codice a 5 bit per un totale di 32 codici dcrivibili, utilizzo di 2 caratteri shift:  1 per le lettere e uno per i numeri per un totale di 64 codici.

## ASCII (American Standard Code for Information Interchange)

Definisce valori per **128 caratteri** ovvero **7 bit** su 8.

- 8 bit che ospitano la codifica di un singolo carattere.
- 33 caratteri (0-31 e 127) di controllo tra cui ripetizioni inutili
    - Backspace [0x08] e Del [0x7F]
    - Carriage Return e Line Feed (causano problemi nei sistemi moderni)
- **1 Bit di parità** dunque il numero di combinazioni si dimezza a 128
- Codfica contigua ed ordinata senza caratteri vuoti o inutilizzati

Tutti le altre codifiche sono caratteri dell’alfabeto latino, maiuscolo, minuscole e punteggiatura.

### EBCDIC (Extended Binary Coded Digital Interchange Code)

Codifica proprieteria di IBM che utilizza tutti gli 8 bit per la codifica evitando di utilizzare il bit di parità (grande affidamento sulla qualità dei chip)

- 56 codici di controllo con molte locazioni vuote
- Lettere non contigue, il secondo semi-byte varia sull’intervallo 0-9 (0x081-0x89, 0x91-0x099, 0xA1-0xA9, ecc.)

### ISO 646-1991

Codifica ISO per permettere la codifica di caratteri nazionali in un contesto ASCII. Vengono sacrificati i caratteri (`# $ @ \ ¬ ` { | } ~`) e vengono lasciati 12 codici liberi per permettere l’aggiunta di caratteri nazionali dei vari linguaggi europei.

Lo standard presenta una International Reference Version (ISO IRV 646) e diverse versioni nazionali.

## Code pages di ASCII

Quando l’hardware diventò più affidabile, tanto da poter omettere il bit di parità, vennero proposte delle estensioni di ASCII per utilizzare i restanti 128 caratteri (128-255).

Di code pages ne esistono diverse anche per singolo utilizzo. Gli utilizzi più frequenti sono l’integrazione di codifiche per alfabeti non europei.

- **Greco**: CP 737
- **Cirillico**: KOI7 e KOI8
    - KOI7 (7bit) utilizza due caratteri di shift per passare ai caratteri latini.
    - Sostituita da UNICODE
- **Arabo**: PC Code page 720, 864, 1256
    - Sostituita da ISO 8859/6
- **Ebraico**: Code Page 862
    - Codifica delle sole consonanti (no vocali o segni diacritici)
- **Codifica CJK**: (Cinese, Giapponese, Coreano)
    - Le tre lingue condividono molti caratteri e storicamente sono state codificate assieme
    - Codifica a 16 bit perché i caratteri sono molti di più di 256 (56k combinazioni totali).

## ISO 8859/1 (ISO Latin 1)

Nessuna delle code pages è standard eccetto ISO Latin 1. 

Come le altre code pages, la ISO Latin 1 è un estensione di ASCII che permette di poter estendere a 256 le codifiche supportate.

Comprende un certo numero di caratteri degli alfabeti europei come gli accenti ecc.

È compatibile inversamente con ASCII, di cui è un’estensione per i soli caratteri >127, quindi non va a sostituire nessun carattere.

**Osservazione:** con le code pages abbiamo tante codifiche diverse per le rappresentazioni su 8 bit per codifiche non latine e alcune a 16 bit per i caratteri orientali non standardizzate che ampliano le gamma possibili combinazioni di caratteri.

Rimane sempre il problema del rispettare una delle regole fondamentali della rappresentazione: la standardizzazione della codifica in modo da non avere ambiguita’.

# Unicode e ISO/IEC 104646

Vengono create due commissioni, una industriale (ISO/IEC), l’altra governativa (Unicode) per standardizzare le codifiche di caratteri.

Sono definite codifiche a lunghezza fissa come UCS-2 e UCS-4 (Universal Character Set) che pero presentano numerevoli bit non significativi a 0 e viene quindi occupato dello spaziono inutilizzato.

Nella codifica Unicode e UCS molti bit non significativi rimangono a 0 e viene occupato dello spazio inutile, dunque nasce UTF (Unicode Transformation Format) a dimensione variabile.

Unicode definisce una PUA (Private Use Area) in cui aziende e case editorali possono implementare il proprio alfabeto di caratteri con la propria codifica.

## Unicode: I pricipi

- **Repertorio universale:** tutti i caratteri di tutti gli alfabeti possibili.
- **Efficienza**: minimo utilizzo di memoria e massima velocita di parsing, in particolare dovuta all’efficienza di operazioni comuni come i raggruppamenti, allineamento e assenza di shift.
- **Font esclusi** dalla codifica.
- **Semantica**: ogni cartattere possiede un suo signifcato preciso, non che proprieta come direzione, esigenza di spaziatura, capacita di combinazione.
- **Ordine logico**: tutte le sottosquenze di uno stesso alfabeto seguono l’ordine alfabetico naturale dei parlanti.
- **Testo semplice**: i codepoint reappresentano caratteri di testo semplice.
- **Unificazione:** i caratteri comuni a lnguaggi diversi vengono unificati in un signgolo codice.
- **Composizione dinamica**: Alcuni caratteri, come le lettere accentate o con modificatori sono combinazioni di frammenti indipendenti. In certi casi di caratteri composti utilizzare due codifiche puo essere creata una codifica equivalente che unifica le codifiche di caratteri composti.
- **Stabilita’:** i codici, una volta assegnati, non possono piu’ essere rimosso e diventano immutabili.
- **Convertibilita’:** esiste un facile meccanismo di conversione tra Unicode e altre codifiche precedenti, in modo da minimizzare gli sforzi di aggiornamento del software.

## UCS-2 e UCS-4

**UCS-2**: schema a 2 byte, estionsione di ISO Latin-1.

**UCS-4**: schema a 31bit in 4 byte, estensione di UCS-2, diviso in gruppi, piani, righe e celle.

![image.png](attachment:42e62269-64df-4c71-a2e4-891f4d67ad25:image.png)

# UTF

Nella maggiorparte dei casi i testi scritti utilizzano un solo alfabeto. Inoltre, la maggiorparte degli alfabeti sta nel BMP (Basic Multilingual Plane) e la maggiorparte di essi sono scritti in ASCII. E’ dunque uno spreco utilizzare quattro byte per ogni carattere in questo caso, dunque sono necessari soltanto una minimaparte dei catatteri di UCS.

UTF (Uniform Transformation Format) e’ un sistema a lunghezza variabile che permette di accedere a tutti i caratteri di UCS in maniera semplificata e piu’ efficiente.

### UTF-16

4 miliardi di combinazioni. Problema perche’ i principali sistemi operativi e linguaggi di programmazione utilizzavano una codifica UCS2 a 2 byte e non sarebbero pasati a 4.

- Viene creato uno standard UTF-16 identico a UCS-2, ma assegnando un significato specifico a 2048 valori chimati coppie di surrogati.
- In UTF-16 i caratteri di BMP sono identiuci a quelli in UCS-2 (16bit), ma una sequenza di una coppia di surrogati (32bit) da accesso ad un code point dei piani 1-16, per un totale di 17 piani = 111206 code point disponibili di cui 1.111.998 assegnabili.
- Col tempo sia UCCS-4 che UTF-8 si sono allineati a codficare solo caratteri nei primi 17 piani. (0-16).

### UTF-8

Permette du accedere a tutti i caratteri definiti di UCS-4, ma invece di utilizzare42 byte, utilizza un numero compreso tra 1 e 4 byte per farlo

- Codici da 0-127 (ASCII a 7 bit), richiedono un byte in cui ci sia 0 al primo bit
- Codici non derivanti dal latino usano 2 byte per carattere
- Codici fondamentali CJK usano 3 byte
- Codici antichi usano 4 byte ciascuno.

![image.png](attachment:04b40afe-a439-4f3d-926d-6b404e3cfcd6:image.png)

![image.png](attachment:76ed5763-70fc-4bf1-966f-024ab09bcc76:image.png)

![image.png](attachment:96db697b-081f-4d91-a7e3-902824666be1:image.png)

## Little-endian e Big-endian

Alcuni processori interpretano i flussi di dati in modo differente, ad esempio i processori generalmente RISC interpretano i dati ponendo il byte piu’ significativo prima (big-endian), mentre i processori generalmente CISC interpretano i dati ponendo prima il byte meno significativo.

Esempio: carattere 4F52 in UCS-2

- bigendian(4F52) → 4F52
- bigendian(4F52) → 524F

Questo causa grandi problemi nell’interpretazione di flussi di dati.

## Byte Order Mark (BOM)

**BOM**: carattere di Unicode indica se il sistema utilizza Little-endian o Big-endian.

ZWNBSP: Zero-Width No-Break Space FEFF(big-endian) carattere utilizzabile in qualunque contesto di whitespace, ma viene suggerito di utilizzarlo all’inizio di un flusso di dati. La versione  FFFE(Little-endian), e’ un carattere proibito in Unicode.

## ISO Latin 1 vs UTF-8

- identici per i testi in inglese (senza lettere con modificatori o accenti)
- Differenze per i testi con presenti lettere con modificatori o accenti. Per questo tipo di carattere UTF-8 utilizza 2 byte, mentre ISO latin 1 ne usa uno solo.

![image.png](attachment:e7d7caad-1ece-4d44-8c5b-c3796fa18374:image.png)

![image.png](attachment:00e6b13e-52ee-4148-80f6-2f89a85d4924:image.png)

---
