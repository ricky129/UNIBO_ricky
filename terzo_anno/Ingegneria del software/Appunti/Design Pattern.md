# Pattern creazionali
## Builder
Il **Builder** è un pattern creazionale che separa la costruzione di un oggetto complesso dalla sua rappresentazione finale. Nello schema classico di Gamma affianca al prodotto un **Builder** e un eventuale **Director**, mentre in Java si usa spesso una variante fluida con una classe statica interna.

Ecco come funziona e quali precisazioni lo chiariscono:

- **Isolamento**: la classe finale, come `Car` o `HttpRequest`, rende `private` il proprio costruttore per impedire l'istanziazione diretta. L'assemblaggio avviene dentro `Car.Builder`, che raccoglie i parametri e chiama il costruttore privato solo nel metodo finale `build()`.
- **Nessuna ricorsione**: in firme come `public Builder setWheels(int wheels)`, `Builder` indica solo il tipo restituito. Il metodo salva il valore e fa `return this`, restituendo cioè il riferimento alla stessa istanza di `Builder` su cui è stato chiamato.
- **Chiamate fluide e opzionali**: proprio perché ogni setter restituisce `this`, puoi concatenare con il punto solo i metodi che ti servono, lasciando eventuali valori predefiniti come `timeoutMs = 3000` in `HttpRequest.Builder`.
- **Costruzione differita e riuso**: finché non invochi `build()`, l'oggetto finale non esiste. Puoi salvare il builder in una variabile con `Car.Builder b = new Car.Builder().setWheels(4);`, completarlo più avanti e chiamare `b.build()` anche più volte per ottenere nuove istanze.
```java
class Car {
    private int wheels;
    private String color;

    // Costruttore privato per evitare l'uso diretto
    private Car(Builder builder) {
        this.wheels = builder.wheels;
        this.color = builder.color;
    }

    // Classe Builder statica
    public static class Builder {
        private int wheels;
        private String color;

        public Builder setWheels(int wheels) { ... }

        public Builder setColor(String color) { ... }

        public Car build() {
            return new Car(this); // Costruisce l'oggetto Car
        }
    }
}

public static void main(String[] args) {
    Car car = new Car.Builder()
        .setWheels(4)
        .setColor("Red")
        .build();
}
```
## Factory method
Permette di creare oggetti senza specificarne la classe concreta quando non è possibile anticiparla. Incapsula la creazione offrendo configurazioni predefinite anziché lasciare al programmatore la scelta diretta. È particolarmente utile quando le informazioni necessarie per istanziare l'oggetto sono disponibili solo a runtime.
```java
// Interfaccia Product: definisce il tipo di oggetti che il factory method creerà
interface Product {
    void use();
}

// ConcreteProductX verranno scritti dopo e collegati col late binding
// Concrete Product: implementano Product
class ConcreteProductA implements Product {
    @Override
    public void use() { ... }
}

class ConcreteProductB implements Product {
    @Override
    public void use() { ... }
}

// Creator: classe astratta che dichiara il factory method
abstract class Creator {
    abstract Product factoryMethod();

    public void someOperation() {
        Product product = factoryMethod();
        product.use();
    }
}

// Concrete Creator: sovrascrivono il factory method per creare i Concrete Product
class ConcreteCreatorA extends Creator {
    @Override
    Product factoryMethod() {
        return new ConcreteProductA();
    }
}

class ConcreteCreatorB extends Creator {
    @Override
    Product factoryMethod() {
        return new ConcreteProductB();
    }
}

// Creator e l'implementazione ConcreteCreatorX vengono scritti subito e lavorano con il tipo Product ma non sanno ancora che tipo di implementazione sarà. e.g., scrivo corri() ma non so se (il mio ConcreteProductX) sarà un uomo o una macchina.

public static void main(String[] args) {
    Creator creatorA = new ConcreteCreatorA();
    creatorA.someOperation();
    Creator creatorB = new ConcreteCreatorB();
    creatorB.someOperation();
}
```
## Abstract factory
Fornisce un'interfaccia per creare famiglie di oggetti imparentati o dipendenti senza specificarne le classi concrete, supportando la coerenza tra i prodotti e rendendo semplice cambiare famiglia.
```java
AbstractFactory f;
AbstractComponent1 c1;
AbstractComponent2 c2;
// Component 1 from Family A
f = new FamilyAFactory();
c1 = f.createComponent1();
// Component 2 from Family C
f = new FamilyCFactory();
c2 = f.createComponent2();
```
## Singleton
Serve a garantire che di una determinata classe esista una sola istanza condivisa in tutto il sistema.
```java
class Singleton {
    private Singleton() {}
    static Singleton theInstance = null;

    static Singleton getInstance() {
        if (theInstance == null)
            theInstance = new Singleton();
        return theInstance;
    }
}

Singleton s = Singleton.getInstance();
```
## Prototype
Specifica i tipi di oggetti da creare tramite un'istanza prototipica e genera nuovi oggetti **clonando il prototipo**, in modo simile a una *fork*. Risulta utile quando la creazione da zero è costosa o complessa: consente di ottenere nuovi oggetti copiandone uno esistente, evitando la dipendenza diretta dalle classi concrete e permettendo di aggiungere attributi a runtime.

La clonazione aumenta però il rischio di bug: si creano oggetti che non appartengono a una classe scritta esplicitamente nel codice, ma vengono definiti a runtime, rendendo più difficile il debug.
```java
abstract class Prototype {
    abstract Prototype Clone();
}

class ConcretePrototype1 extends Prototype {
    Prototype Clone() {
        return new ConcretePrototype1(this); // copia di sé stesso
    }
}

class Client {
    void operation(Prototype prototype) {
        Prototype p = prototype.Clone();
    }
}
```
# Pattern strutturali
## Adapter e Bridge
Entrambi introducono un livello di indirezione tra il client e uno o più oggetti tramite delega e composizione, ma con intenzioni diverse: **Adapter** collega interfacce incompatibili, spesso per integrare componenti già esistenti, mentre **Bridge** separa astrazione e implementazione affinché le due dimensioni possano evolvere indipendentemente.
### Adapter
Converte l'interfaccia di una classe in un'interfaccia attesa dal client, permettendo a classi altrimenti incompatibili di collaborare. L'adapter non cambia necessariamente il comportamento dell'oggetto adattato: traduce le chiamate e, se necessario, i dati scambiati. Si usa soprattutto per integrare codice legacy o librerie di terze parti senza modificare né il client né la classe adattata.

Ruoli tipici:
- **Client**: usa l'interfaccia che conosce.
- **Target**: interfaccia richiesta dal client.
- **Adaptee**: classe esistente con un'interfaccia incompatibile.
- **Adapter**: implementa `Target` e inoltra le richieste ad `Adaptee`, convertendole.

**Esempio**: il client si aspetta un metodo `paga(importo)`, mentre una libreria esistente espone `eseguiPagamento(valore, valuta)`. Un `Adapter` implementa `paga`, aggiunge la valuta richiesta e inoltra la chiamata alla libreria.
#### Adapter a oggetti: aggregazione e composizione
L'adapter contiene un riferimento all'`Adaptee` e delega a esso il lavoro. È l'approccio più flessibile: funziona anche senza ereditarietà multipla e può adattare un oggetto scelto a runtime. Espone l'interfaccia `Target`, mentre al suo interno invoca i metodi dell'oggetto aggregato e converte eventuali parametri o risultati.
```java
public interface Target {
    void request();
}

public class Adaptee {
    public void specificRequest() {
        // implementazione
    }
}

public class Adapter implements Target {
    private final Adaptee adaptee;

    public Adapter(Adaptee adaptee) {
        this.adaptee = adaptee;
    }

    @Override
    public void request() {
        adaptee.specificRequest();
    }
}
```
#### Adapter a classi: ereditarietà
L'adapter eredita da `Target` e da `Adaptee`, oppure implementa `Target` ed estende `Adaptee` a seconda del linguaggio. Può riutilizzare direttamente l'implementazione dell'`Adaptee`, ma dipende dalle classi concrete e richiede il supporto all'ereditarietà multipla, o una combinazione equivalente di estensione e implementazione di interfacce. In genere non permette di scegliere e sostituire liberamente l'`Adaptee` a runtime.
```cpp
class Adapter : public Target, private Adaptee {
public:
    void Request() override {
        SpecificRequest();
    }
};
```
### Bridge
![[Pasted image 20261019144235.png]]
Separa l'**astrazione** dalla sua **implementazione**, consentendo di svilupparle e farle variare indipendentemente. L'astrazione definisce le operazioni offerte al client e mantiene un riferimento a un oggetto implementatore, che fornisce le operazioni di basso livello. L'astrazione delega all'implementatore invece di dipendere da una sua sottoclasse specifica.

Ruoli tipici:
- **Abstraction**: interfaccia usata dal client; contiene un riferimento a `Implementor`.
- **Refined abstraction**: estende l'astrazione con varianti o comportamenti più specifici.
- **Implementor**: interfaccia comune alle implementazioni concrete, non necessariamente identica a quella dell'astrazione.
- **Concrete implementor**: realizza le operazioni di basso livello.

**Esempio**: `Forma` può avere sottoclassi `Cerchio` e `Rettangolo`, mentre la parte di rendering può avere implementazioni `RendererVettoriale` e `RendererRaster`. Con il bridge, ogni forma delega il disegno a un `Renderer`: si possono combinare forme e renderer senza creare tutte le sottoclassi della combinazione, come `CerchioVettoriale`, `CerchioRaster`, `RettangoloVettoriale` e `RettangoloRaster`.

Il bridge si usa quando ci sono due o più assi di variazione indipendenti e la gerarchia di ereditarietà rischia di esplodere. L'implementazione può essere scelta o sostituita tramite composizione, anche a runtime.
```java
interface Implementor {
    void operationImp();
}

class ConcreteImplementationA implements Implementor {
    @Override
    public void operationImp() {
        // ...
    }
}

abstract class Abstraction {
    protected Implementor imp;

    public Abstraction(Implementor imp) {
        this.imp = imp;
    }

    public void operation() {
        imp.operationImp();
    }
}

class RefinedAbstraction extends Abstraction {
    public RefinedAbstraction(Implementor imp) {
        super(imp);
    }

    // estende Abstraction con comportamenti specifici
}
```
## Proxy
Simile per implementazione all'adapter, ma l'oggetto o la classe proxy viene usato per la presentazione. Può essere impiegato per accesso remoto, accesso virtuale e sicurezza. Il proxy si trova vicino alla risorsa a cui deve accedere, mentre il codice utente interagisce solo con il proxy.
```java
abstract class Entity {
    abstract void operation();
}

class RealEntity extends Entity {
    void operation() { /* implementazione reale */ }
}

class Proxy extends Entity {
    private RealEntity refEntity;

    void operation() {
        refEntity.operation();
    }
}
```
# Pattern comportamentali
Riguardano algoritmi e assegnazioni di responsabilità.
## Visitor
Permette di definire nuove operazioni, come un nuovo metodo, da applicare a ogni elemento di una struttura dati senza doverla modificare. È l'oggetto visitato a decidere esattamente cosa fare: `Leaf 1` e `Leaf 2` accettano il visitor e decidono se e come utilizzarlo.
![[Pasted image 20261019152428.png]]
Nel pattern Visitor una funzione esterna viene applicata alla struttura dati, come un `filter`, mentre nel pattern Strategy si definisce direttamente quale azione eseguire.
```java
abstract class Visitor {
    abstract void visitX(Leaf1 l);
    abstract void visitY(Leaf2 l);
}

abstract class Element {
    abstract void accept(Visitor v);
}

class Leaf1 extends Element {
    void accept(Visitor v) { v.visitX(this); }
}

class Leaf2 extends Element {
    void accept(Visitor v) { v.visitY(this); }
}

class Composite extends Element {
    private List<Element> children;

    void accept(Visitor v) {
        for (Element o : children)
            o.accept(v);
    }
}
```
## Catena di responsabilità
Quando una richiesta può essere gestita da una serie di oggetti, viene inoltrata lungo la catena finché uno di essi non la prende in carico. Se nessuno la gestisce, interviene una gestione di default. Questo è il meccanismo con cui vengono gestiti gli intent in Android.
```java
abstract class Handler {
    protected Handler successor;
    abstract void handleRequest(Request r);
}

class Handler1 extends Handler {
    void handleRequest(Request r) {
        if (canServe(r))
            serve(r);
        else if (successor != null)
            successor.handleRequest(r);
        else
            throw new RequestNotSatisfiedException();
    }
}

// Client:
myHandler.handleRequest(r);
```
