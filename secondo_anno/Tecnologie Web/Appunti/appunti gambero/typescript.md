[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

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
