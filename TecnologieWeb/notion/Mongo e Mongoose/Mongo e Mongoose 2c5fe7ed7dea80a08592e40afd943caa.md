# Mongo e Mongoose

Date: December 10, 2025
Created by: Riccardo Marchesini
Last updated time: January 31, 2026 9:28 AM

**Databse noSQL**: senza schema fisso, strutture a documenti, oggetti, coppie chiave-valore, grafi, flessibilità e scalabilità orizzontale, ottimi per dati eterogenei, dinamici, senza struttura. Equivalente in performance ai db sql quando si parla di relazioni n-n.

# MongoDB

Memorizza strutture JSON organizzati in **collezioni**, una struttura gerarchica simile alle directories. I **documenti** sono strutture di contenimento di dati omogenei. I **campi** sono le celle della riga, contengono valori di riferimento al documento. Non ha schemi ma è possibile definirli con **Mongoose**, forzando omogeneità tra i vari documenti di una collezione.

coppie chiave-valore → documenti → collezioni → database. Creati esplicitamente al primo utilizzo.

Per **inserire dati**:

```jsx
const client = new MongoClient(uri);
try {
  let dbname = 'mySite';
  let coll = 'myCollection';
  let data = {
    name: 'Fabio Vitali',
    age: 28,
    url: 'http://www.fabiovitali.it',
    tags: ['Development', 'Design'],
  };
  let result = await client.db(dbname).collection(coll).insertOne(data);
} catch (e) {
  alert('something went wrong');
}
```

```jsx
const client = new MongoClient(uri);
try {
  let dbname = 'mySite';
  let coll = 'myCollection';
  let data = [
    {
      name: 'Fabio Vitali',
      age: 28,
      url: 'http://www.fabiovitali.it',
      tags: ['Development', 'Design'],
    },
    {
      name: 'Angelo Di Iorio',
      age: 26,
      url: 'http://www.angelodiiorio.it',
      tags: ['Programming', 'Systems'],
    },
  ];
  let result = await client.db(dbname).collection(coll).insertMany(data);
} catch (e) {
  alert('something went wrong');
}
```

La **risposta del server** sarà:

```json
{
	“acknowledged”: true;
	"insertedIds": {
	"0", "62694126e084590335f12f44"
	}
}
```

## CRUD

![image.png](Mongo%20e%20Mongoose/image.png)

![image.png](Mongo%20e%20Mongoose/image%201.png)

## Server

Node accede attraverso una connessione HTTP all’eseguibile (container) MongoDB, specificando username e password, ricevuti quando fatto partire il container docker, da mettere dentro .env.

Per **accedere ad una collection** su un database:

```jsx
const express = require('express');
const { MongoClient } = require('mongodb');
const app = express();
const uri = process.env.DB_URI || 'mongodb://user:pwd@host:27017';
const port = process.env.PORT || 3000;
app.use(express.json());
app.get('/api/users/search', search);
app.post('/api/users/promote', promote);
app.listen(port, () => {
  console.log('Server in ascolto su http://localhost:' + port);
});
```

`search` e `promote` sono due callbacks, quindi avranno bisogno di `(req, res)` .

```jsx
async function search(req, res) {
  const client = await MongoClient.connect(uri);
  try {
    const users = client.db('mySite').collection('users');
    const body = req.body || {};
    const query = { isActive: true };
    if (body.city) query.city = body.city;
    if (body.minScore) query.score = { $gte: body.minScore };
    if (body.interest) query.interests = { $in: [body.interest] };
    const results = await users.find(query).sort({ score: -1 }).toArray();
    res.json(results);
  } catch (e) {
    console.error(e);
    res.status(500).json({ error: 'Internal server error' });
  }
  await client.close();
}
```

```jsx
async function promote(req, res) {
  const client = await MongoClient.connect(uri);
  try {
    const users = client.db('mySite').collection('users');
    const body = req.body || {};
    const query = { isActive: true };
    if (body.city) query.city = body.city;
    if (body.minScore) query.score = { $gte: body.minScore };
    const update = {
      $addToSet: { tags: body.tagToAdd || 'promoted' },
    };
    const result = await users.updateMany(query, update);
    res.json({
      matched: result.matchedCount,
      modified: result.modifiedCount,
    });
  } catch (e) {
    console.error(e);
    res.status(500).json({ error: 'Internal server error' });
  }
  await client.close();
}
```

# Mongoose

![image.png](Mongo%20e%20Mongoose/image%202.png)

Sempre client-side
– Manipolazione del DOM, UI, animazioni. Logica puramente di presentazione (mostra/nascondi, paginazione)
– Gestione eventi utente (click, tasti, drag&drop).
– Validazione “di cortesia” dei form (feedback immediato).
– Logica utente: geolocalizzazione, notifiche, clipboard, media, ecc.
– Accesso ad API del browser: window, document, ecc.
– Storage locale non sensibile: localStorage, ecc.

Sempre server-side
– Permanenza dei dati e storage: database e filesystem del server.
– Autenticazione utente e autorizzazioni.
– Gestione di credenziali e chiavi segrete: API key, token, password, etc.
– Business rules che non devono essere visibili/manipolabili dal client.
– Business rules che non debbono essere modificate dal client (il client è compromesso per definizione)
– Log applicativi affidabili e audit trail.

Si può scegliere se client-side o server-side
– Rendering HTML: tutto client-side (SPA), tutto server-side (SSR), ibrido.
– Routing applicativo: router lato client, routing REST lato server, combinazioni.
– Validazione dati (di solito: duplicata client+server).
– Formattazione e trasformazione dati (sorting, filtri, ricerche non critiche).
– Caching di dati non sensibili.
– Parte della logica di state management