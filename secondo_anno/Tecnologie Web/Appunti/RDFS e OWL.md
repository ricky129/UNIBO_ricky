[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: December 17, 2025
Created by: Riccardo Marchesini
Last updated time: February 1, 2026 11:34 AM

In RDF semplice le seguenti sono affermazioni lecite perché non c’è rapporto di coerenza: Umberto Eco è di tipo libro.

```json
@prefix : <http://www.mysite.com/books/>.
@prefix foaf: <http://xmlns.com/foaf/0.1/>.
@prefix db: <https://dbpedia.org/>.
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>.
:Il_nome_della_rosa
foaf:made db:umbertoeco.
db:umbertoeco
rdf:type foaf:writer;
rdf:type :book;
```

Introduco due proprietà:

# RDF Schema

Gerarchie di classi e sottoclassi. Introduco dei modelli molto semplici, inferenze: c1 è sottoclasse di c2.

```json
– ?e1 rdf:type ?c1.
?c1 rdfs:subClassOf ?c2.
– ?e1 ?p1 ?v.
?p1 rdf:domain ?c3.
?e1 rdf:type ?c2.
?e2 rdf:type ?c3.
db:umbertoeco rdf:type foaf:writer.
foaf:writer rdfs:subClassOf foaf:Person.
db:umbertoeco rdf:type foaf:Person.
```

# OWL

modello a vincoli che gestisce la coerenza. c7 è disgiunto con c8. non posso dire che c4 è sia di tipo c7 che c8.

Definisce molte più proprietà di RDFS
– sulle classi: `intersectionOf, unionOf, complementOf, disjointWith,
differentFrom, sameAs`, etc.
– sui predicati: `transitiveProperty, SymmetricProperty,
reflexiveProperty, functionalProperty`, etc.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDFS%20e%20OWL/image.png)

# SPARQL

Permette di fare ricerche su un dataset RDF con dei filtri che posso definire, e restituisce tabelle di dati, non triple.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDFS%20e%20OWL/image%201.png)

## SPARQL Update

Usa una sintassi simile a SPARQL per fare manipolazioni
di dati su un database RDF: inserimenti, modifiche,
cancellazioni, ecc.
• I comandi di inserimento semplicemente aggiungono
triple al database.
• I comandi di modifica e cancellazione permettono
prima di selezionare, attraverso un grafo con variabili,
quali triple modificare, poi indicano come modificarle.

## SPARL Insert

```json
PREFIX foaf: <http://xmlns.com/foaf/0.1/>
PREFIX bibo: <http://purl.org/ontology/bibo/>
PREFIX dc: <http://purl.org/dc/terms/>
PREFIX bibo: <http://purl.org/ontology/bibo/>.
PREFIX : <http://www.mysite.com/books/>
INSERT DATA {
db:umbertoeco foaf:made :Pendolo_di_focault.
db:umbertoeco foaf:made :Isola_del_Giorno_Prima.
db:umbertoeco foaf:made :Baudolino.
:Pendolo_di_focault
a bibo:Book;
dc:title "Il Pendolo di Foucault";
dc:date "1988".
:Isola_del_Giorno_Prima
a bibo:Book;
dc:title "L'Isola del Giorno Prima";
dc:date "1994".
:Baudolino
a bibo:Book;
dc:title "Baudolino";
dc:date "2000".
}
```

## SPARQL Update - DELETE

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDFS%20e%20OWL/image%202.png)

# Quindi

Ha senso usare il modello tabellare (è MOLTO efficiente) quando i dati sono molto regolari e prevedibili (ad esempio esiste uno schema). Anche le relazioni M-N sono efficienti, ma strutture irregolari o molto sparse richiedono di complicare loschema in maniera molto evidente e onerosa.

- Ha senso usare un modello ad albero quando le relazioni sono per lo più di tipo 1-N (è molto efficiente), meno per le relazioni M-N. La irregolarità dei dati non dà problemi.
- Ha senso usare un modello a grafo se i dati sono MOLTO irregolari, con relazioni arbitrarie e complesse, sia di tipo 1-N sia di tipo M-N, e se abbiamo bisogno di inferenze (dati che non sono espliciti ma sono ottenibili per deduzione). Poco efficiente per dati regolari.