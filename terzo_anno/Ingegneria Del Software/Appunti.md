# Design Pattern
## Factory Method
Creare oggetti senza specificare la classe perché in una certa situazione non la si può anticipare. Nascondere e non dare al programmatore la possibilità di scegliere cosa deve fare ma dare delle configurazioni predefinite. Serve soprattutto quando l'informazione di cui ho necessità per creare l'oggetto è un'informazione di cui ho disposizione solo a runtime.
## Prototype
permette di creare un oggetto identico a quello che stiamo per creare, una specie di fork. Creo l'oggetto copiandolo, evitando la dipendenza da classi, aggiungendo attributi a runtime.
Il clone aumenta il rischio di bug perché creo oggetti che non appartengono a nessuna classe scritta, ma solo a una creata a runtime, quindi non posso fare debug e altre cose.
# Adapter e Bridge
Sono pattern strutturali che introducono un livello di indirezione tra il client e uno o più oggetti. Risolvono però problemi diversi: **Adapter** rende compatibili interfacce già esistenti; **Bridge** separa due dimensioni che devono poter evolvere indipendentemente.
## Adapter
Converte l'interfaccia di una classe in un'interfaccia attesa dal client, permettendo di collaborare a classi che altrimenti sarebbero incompatibili. L'adapter non cambia necessariamente il comportamento dell'oggetto adattato: traduce le chiamate e, se necessario, i dati scambiati.

Ruoli tipici:
- **Client**: usa l'interfaccia che conosce.
- **Target**: interfaccia richiesta dal client.
- **Adaptee**: classe esistente con un'interfaccia incompatibile.
- **Adapter**: implementa `Target` e inoltra le richieste ad `Adaptee`, convertendole.

### Adapter a oggetti (aggregazione/composizione)
L'adapter contiene un riferimento all'`Adaptee` e delega a esso il lavoro. È l'approccio più flessibile: funziona anche senza ereditarietà multipla e può adattare un oggetto scelto a runtime. In pratica, l'adapter espone l'interfaccia `Target`, mentre al suo interno invoca i metodi dell'oggetto aggregato e converte eventuali parametri o risultati.

### Adapter a classi (ereditarietà)
L'adapter eredita da `Target` e da `Adaptee` (o implementa `Target` ed estende `Adaptee`, a seconda del linguaggio). Può riutilizzare direttamente l'implementazione dell'`Adaptee`, ma dipende dalle classi concrete e richiede il supporto all'ereditarietà multipla, oppure una combinazione equivalente di estensione e implementazione di interfacce. In genere non permette di scegliere e sostituire liberamente l'`Adaptee` a runtime.

**Esempio:** il client si aspetta un metodo `paga(importo)`, mentre una libreria esistente espone `eseguiPagamento(valore, valuta)`. Un `Adapter` implementa `paga`, aggiunge la valuta richiesta e inoltra la chiamata alla libreria.

Si usa soprattutto per integrare codice legacy o librerie di terze parti senza modificare né il client né la classe adattata.
## Bridge
![[Pasted image 20261019144235.png]]
Separa l'**astrazione** dalla sua **implementazione**, consentendo di svilupparle e variare indipendentemente. L'astrazione definisce le operazioni offerte al client e mantiene un riferimento a un oggetto implementatore; quest'ultimo fornisce le operazioni di basso livello. L'astrazione delega all'implementatore invece di dipendere da una sua sottoclasse specifica.

Ruoli tipici:
- **Abstraction**: interfaccia usata dal client; contiene un riferimento a `Implementor`.
- **Refined Abstraction**: estende l'astrazione con varianti o comportamenti più specifici.
- **Implementor**: interfaccia comune alle implementazioni concrete, non necessariamente identica a quella dell'astrazione.
- **Concrete Implementor**: realizza le operazioni di basso livello.

**Esempio:** `Forma` può avere sottoclassi `Cerchio` e `Rettangolo`; la parte di rendering può avere implementazioni `RendererVettoriale` e `RendererRaster`. Con un Bridge, ogni forma delega il disegno a un `Renderer`: si possono combinare forme e renderer senza creare tutte le sottoclassi della combinazione (come `CerchioVettoriale`, `CerchioRaster`, `RettangoloVettoriale` e `RettangoloRaster`).

Il Bridge si usa quando ci sono due o più assi di variazione indipendenti e la gerarchia di ereditarietà rischia di esplodere. L'implementazione può essere scelta o sostituita tramite composizione, anche a runtime.

**Differenza chiave:** Adapter collega interfacce incompatibili, spesso per integrare componenti già esistenti; Bridge progetta una separazione tra astrazione e implementazione per permettere a entrambe di evolvere. Entrambi usano delega/composizione, ma con intenzioni diverse.

# Proxy Pattern
Simile all'implementazione dell'adapter ma l'oggetto/classe proxy è usato per la presentazione. Possono essere usati per accesso remoto, accesso virtuale e per sicurezza. Il proxy sta vicino alla risorsa che deve accedere, mentre il codice utente no e parla al proxy.
## Pattern comportamentali
Riguardano algoritmi e assegnazioni di responsabilità.
## Visitor Pattern
Permette di definire operazioni, come un nuovo metodo, che devono essere applicate ad ogni elemento di una struttura dati senza doverla modificare. L'oggetto visitato decide esattamente che cosa fare. Leaf 1 e 2 accettano il visitor e decidono come e se utilizzarlo.
![[Pasted image 20261019152428.png]]
Nel visitor ho una funzione esterna che si applica alla mia struttura dati, come un filter, mentre la strategy definisce che azione devo andare a fare.
## Catena di responsabilità
Quando ho una serie di oggetti che rispondono a una richiesta, quest'ultima viene passata su per la catena finché un oggetto non la gestisce. Se nessuno risponde viene data una gestione di default. In questo modo vengono gestiti gli intent di Android.
