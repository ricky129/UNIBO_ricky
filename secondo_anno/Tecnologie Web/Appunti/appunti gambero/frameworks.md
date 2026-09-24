[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# ramework a Componenti

## Angular

Non è retrocompatibile con Angular.js, prodotto ufficiale.

Fornisce un ecosistema di elementi che permette di creare applicazioni molto complesse e non solo un motore per la modifica di template.

Esiste un modo corretto di operare (linee guida molto precise).

- Modalità per la creazione di componenti
- Utilizzo di **Typescript**

Testing adeguato: testing in maniera separata dei singoli elementi

- **Unit testing**: verifica della solidatà di goni singolo componente dell’applicazione, sia con l’interazione tra gli altri componenti, sia stand-alone.

Rivoluzionati come concetti il template e MVC.

AnguarJS è un add-on di una pagina HTML base.

In angular il documento HTML è completamente vuoto o con poche informazioni, angular crea ed estende un DOM che si modifica in runtime. (lentezza di startup, che è stato parzialmente patchato con il server-side rendering).

- Moduli: macro-componenti che interagiscono bene tra di loro e diventano un compontente unico e ben funzionante.
- Direttiva: componenti speciali che cambiano il comportamente del markup e il DOM che viene generato. Introdotte dal decoratore @Directive
- Componenti
- Routing

Cambia il modello di progettazione e gestione della directory di progetto

- Pipeline
- Angular-CLI: gestisco e mentengo la struttura complessiva gestisco build e deploy.
    - 1 componente = 4 file

Dalla creazione di un nuovo componente posso utilizzare un nuovo tag nella mia pagina html.

---

# React.js

React non è opinionato: flessibile

React nasce come motore di templating, poii diventa application framework per browser. Con react native anche un ambiete di progettazione integrato che comprende anche gli ambienti mobili.

Non lavora con DOM, ma con struttura dati in memoria che viene riallineata con la visualizzazione sul browser in specifici momenti.

### Motore di Templating

- Virtual DOM: cambia una copia del DOM (struttura dati), ad un tempo preciso aggiorno i DOM con il Virtual DOM.
- O Quindi cambio una parte dello store, aggiorno il virtual DOM e ad una scansione temporale decisa viene riallineato con il DOM.
- Rendering Universale: lo store cambia in base al sistema operativo
- Next.js permette di utilizzare la server-side rendering per renderizzare preventivamente
- JSX: mix tra Javascriot, HTML, XML e CSS è il modo in cui vengono scritti i template in React.
    - Non esiste separazione sintattica.
    - Definisce (non delle classi), ma dei costruttori del prototype
    - Crea nuovi componenti (<Ciao />)
    - Babel (interprete) legge JSX
- Molta compatibilità con Preact

---

# Vue.js

Nasce come una fork semplificata di Angular

Nasce come motore di template, evolve verso motore a template.

### Motore di Templating

- Una struttura unica mantiene tutti i dati visibili all'applicazione in un'unica struttura dati. Ogni formula di interpolazione nel documento accede a questa struttura dati in maniera diretta.
- Organizzato per singoli frammenti
- Reattività: funzioni di callback che interagiscono direttamente con i dati e aggiornano il DOM immediatamente. (Utilizzo solo di oggetti)
- Progressive

**Single File Component**: contiene al massimo 3 parti.

- Template HTML da inserire nel DOM
- GLi stili CSS locali da non condividere
- Dati su cui effettuare le operazioni
- I metodi sono visibili solo localmente

## Web components

 modello di componentistica all’interno dei browser più semplificato

- Custom element esensione
- Shadow dom: DOM inattivo e protetto in cui preparo la visualizzazione definitiva della pagina da mostrare nel DOM originale
- Template HTML: frame vuoti con sintassi di interpolazione

Faccio interpolazione sui template, lo passo allo Shadow DOM e lo mostro, quando completo, nel DOM.

Definisco una classe associata ad un modal

## HTMX

Aggiunta di componenti standard di tipo script all’interno di HTML. Parallelismo con Bootstrap per CSS.

---

# Concetti comuni

- Componenti: contene
    - Markup attraverso
    - Template
    - Stile (frammenti di CSS locali)
        - CSS di tema (colori, font, margini ecc.)
        - CSS di componente
    - Logica: interazioni tra le parti del markup e di interpolazione
- Ricezione di dati in ingresso: props
- Comunica verso l’esterno con eventi e funzioni di callback.
- Template: frammento di html bas eche viene usato per generare il DOM finale della mia visualizzazione
- Interpolazione: Prendo informazini disponibili nello scope del mio componente e le vado porre in locazioni precise del mio componente.
- Props: infoazioni dall’esterno inviate al mio componente da parte di altri componenti o dall’esterno
- Stato: informazioni che un componente conosce su se stesso
- Pagina: componente wrapper che contiene tanti altri componenti.

---

# Pipeline

- Edit-Save-Reload (vecchio metodo)
- Build pipeline: sequenza di strumenti che vengono attivati per passare dai sorgenti all’oggetti finiti.

## Concetti Comuni

- CLI: crea progetti, genera file, lancia dev server e build
- Dev Server: server web in locale che serve l’app, osserva i file e ricarica automaticamente la pagina quando salvi.
- Transpiling: traduzione da sorgente a linguaggio comprensibile dal browser Ts → js
- Bundler: prende molti gile e li impacchetta in pochi asset ottimizzati per browser.
- Processo che esegue transpiling, bunfling, minificazione (identificazione eottimizzazione del codice ripetuto) e ottimizzazioni: produce i file di produzione da mettere online.
- Test & Lint: controlli automatici su correttezza e stile del codice
- Deploy: pubblicazione finale dei file di build sulla macchina ospite o su cloud.

# Angular

Numero ampio di file di configurazione da tenere aggiornato. Utilizzo la CLi per fare questo.

---

05/12/2025

# Typechecking

In javascript i valori sono tipati, ma le variabili, parametri e i valori di ritorno delle funzioni non lo hanno. Ed esiste il cosiddetto casing implicito.

- Static checking o analisys, ovvero il controllo della sintassi del codice ancora prima che esso sia eseguitp
- Debugging: eseguo riga per riga il codice e guardo in base a ciò che mi aspetto che esso mi restituisca

È importante prevenire, prima del runtime eventuali problemi di sintassi.

Typescript è un sovrainsieme di JavaScript ed è un linguaggio open source rilasciato da microsoft, nato per rendere più agevole l’analisi statica dei tipi in JavaScript. Il compilatore Typescript si occupa di fare il transpilling verso Javascript.

Vengono introdotti i compile time error.

- Annotazioni implicite di tipo per inferenza
    - `const el = 'Hello World'`
    - `let num = 16`
- Annotazioni esplicite di tipo
    - `const el: string = 'Hello World'`
    - `let num: number = 16`
- Dichiarazioni di tipo in funzioni e array
    
    ```yaml
    function add(a:number, b:number): number {
    return a+b;
    }
    let arrayOfNumbers: number[] = [1,2,3,4]
    ```
    
- Creazione di nuovi tipi (generics)
    
    `type arrayOfStrings = Array<string>;`
    `let aos: arrayOfStrings = ['a', 'b', 'c'];`
    
- Sistema di tipi generici (any)
    - `let abc: any = {a: 'x', b: 15, c: new Date()}`;
- Interfaccia
    
    ```yaml
    interface Person {
    name: string;
    age: number
    }
    
    let user: Person = {
    name: "Mario".
    age: 21
    };
    ```
    

È possibile fare le classi con metodi private e public

```yaml
class Person {
private fiscalcode: string;
public name: string;
public age: number;
constructor(name: string, age: number, cf:string) {
this.name = name;
this.age = age;
this.fiscalcode = cf
}
toString(): string {
return `${this.name} (cf: ${this.fiscalcode}) ha ${this.age} anni.`
}
}
let mario = new Person('Mario', 21, "BTTMRA97C12A944T") ;
let lucia = new Person('Lucia', 23, "MSVLCU02D48A944S") ;
alert(lucia.toString())
```

Estensioni di classi con static e readonly

```yaml
class Employee extends Person {
static numOfEmployee: number = 0;
readonly cmp: string = "ACME";
private id: number;
constructor(name: string, age: number, cf:string) {
super(name, age, cf);
Employee.numOfEmployee++
this.id = Employee.numOfEmployee;
}
toString(): string {
return `${this.name} (matricola: ${this.cmp}-${this.id}), ${this.age}.`
}
}
let mario = new Employee('Mario', 21, "BTTMRA97C12A944T") ;
let lucia = new Employee('Lucia', 23, "MSVLCU02D48A944S") ;
alert(lucia.toString())
```

Decoratori:

Modo per caratterizzare funzioni in modo tale da farla derivare dalla funzione decoratrice per creare insiemi di sottoclassi che hanno alla base le stesse caratteristiche.

---
