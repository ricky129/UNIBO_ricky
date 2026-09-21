---
cover: "![[tecnologie_web.jpg]]"
tags:
  - corso
codice: "88566"
cfu: 9
durata: 1o semestre
stato: Finito
ssd: INF/01
virtuale: https://virtuale.unibo.it/course/view.php?id=69315
appunti: "[[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|Apri appunti]]"
---

↑ The `Assignments` section above is where you can add assignments for this course.

## Modalità d’esame

L'esame è diviso in due parti: la presentazione di gruppo del progetto e una prova scritta individuale.

La presentazione del progetto è di gruppo, e tende a verificare la correttezza, completezza ed interoperabilità della applicazione web, nonché il contributo individuale allo svolgimento complessivo del lavoro

### Scritto

Circa 20 domande da svolgersi su computer del laboratorio

- Circa 70% domande multiple choice e 30% domande aperte;
- Tutti gli argomenti del corso;
- Enfasi sulla capacità di comprendere i problemi e trovare una soluzione rapida;
- Sulle slide non ci sono le risposte esatte: bisogna ragionare.

**Esempio**

1. Dato il seguente codice Javascript, cosa viene scritto sulla console?
(Nella risposta potete mettere gli spazi e i ritorni a capo che preferite)
    
    ```jsx
    var o = {} ;
    o.primo = {x:'y'} ;
    o['secondo'] = new Array(1,2,3,4) ;
    o.secondo[0] = 5 ;
    o['primo'].z='w' ;
    console.log(JSON.stringify(o)) ;
    ```
    
    **Risposta**:
    
    ```jsx
    {
    "primo": {
    "x": "y",
    "z": "w"
    },
    "secondo": [5,2,3,4]
    }
    ```
    
2. "Per le lingue basate sull'alfabeto latino non c'è differenza tra le codifiche ISO-Latin-1 e UTF-8". Vero o falso? Fornire un esempio di codifica se vero, la frase corretta se falso.
    
    **Risposta**: Falso. Per le lingue basate sull'alfabeto latino queste codifiche coincidono per i primi 128 caratteri, e per i successivi 128 UTF-8 richiede due byte e non uno.
    
3. Dato il frammento `<p id="p01" class="example">Some text</p>`, e le
seguenti regole CSS, qual è lo stile associato al frammento?
    
    ```css
    p {
    font-family: Arial;
    font-size: 12pt;
    color: black;
    }
    .p01 {
    color: green;
    }
    #example {
    color: red;
    }
    ```
    
    **Risposta**:
    
    font-family: Arial;
    font-size: 12pt;
    color: black;
    
4. Qual è la funzione dei seguenti tag in HTML? Fornire un esempio non banale del loro uso.
    
    ```html
    <input>
    <section>
    ```
    
    **Risposta**: 
    
    - `<input>` introduce la maggior parte dei widget interattivi di un form;
    - `<section>` organizza il testo in sezioni indipendenti.

## Valutazione dell’esame

Scritti e progetti vengono valutati in trentesimi
Lo scritto pesa il 50% del voto finale
Il progetto pesa il 50% del voto finale
Il progetto ha notevoli variazioni di valutazione:
Il progetto viene valutato in trentesimi.
Il progetto base, realizzabile praticamente anche solo seguendo le esercitazioni, si converte in un voto da 18 a 24 (da mediare con il voto dello scritto)
Il progetto con un modulo aggiuntivo si converte in un voto da 18 a 27 (da mediare con il voto dello scritto)
Il progetto con i due moduli aggiuntivi genera un voto da 18 a 33 (da mediare con il voto dello scritto)

![image.png](UNIBO_ricky/Personale/StudentPlanner/Courses/Tecnologie%20web/image.png)

---

## Quick links

- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|Apri Indice Completo degli Appunti]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Domande aperte prep esame|Domande aperte preparazione esame]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Esame_Web-2.pdf|Esame_Web-2.pdf]] — Traccia e indicazioni d'esame
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/ArtAround|ArtAround]] — Specifiche progetto d'esame

### Appunti delle Lezioni (Prof. Vitali)
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Approfondimento sulla sintassi di HTML|HTML]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/CSS|CSS]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/URI URL Route|URI, URL e Route]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Client-Server|Client-Server]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/HTTP|HTTP]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Introduzione Javascript|Introduzione JS]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Javascript avanzato|JS Avanzato]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Javascript Temi trasversali|JS Temi Trasversali]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Node + Express|Node + Express]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Mongo e Mongoose|Mongo e Mongoose]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/React|React]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Semantic Web|Semantic Web]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/RDF|RDF]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/RDFS e OWL|RDFS e OWL]]

### Appunti Monografici (Gambero)
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/uri|Gambero: URI]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/html|Gambero: HTML]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/css|Gambero: CSS]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/http|Gambero: HTTP]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/javascript|Gambero: JavaScript]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/ajax|Gambero: AJAX]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/rest|Gambero: REST]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/components|Gambero: Components]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/semanticweb|Gambero: Semantic Web]]
- [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/appunti gambero/typescript|Gambero: TypeScript]]

### Risorse Esterne
- [Esercitazioni CSS - Tecnologie Web](https://gspinaci.dev/esercizi_tw/)
- [TW 2022-2023](https://site212248.tw.cs.unibo.it/)
- [Javascript examples](http://www.fabiovitali.it/TW/2025/js/)