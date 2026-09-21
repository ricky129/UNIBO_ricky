[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: December 3, 2025
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: December 3, 2025 11:18 AM

Scrivere il monitor nmeet che ha una funzione di interfaccia:

`float nmeet(unsigned int n, float val)`

La funzione nmeet blocca il processo chiamante fino a quando n processi abbiano richiamato nmeet con parametro n.

(es due processi che hanno chiamato la nmeet con n=3 rimangono bloccati, quando un terzo processo chiama nmeet con n=3, i tre processi continuano l'esecuzione.) Il valore di ritorno di nmeet e' la media dei valori 'val' passati dagli n processi che hanno sbloccato la chiamata nmeet.

```c
monitor nmeet
wa: dynarray {int nwait, float sum, condition c} .....simile ai dict python
float average
pe float nmeet(unsigned int n, float val):
	if n not in wa:
		// new(wa[n])
		wa[n].nwait = 0
		wa[n].sum = 0.0
	wa[n].nwait++
	wa[n].sum += val
	if n == wa[n].nwait:
	average = wa[n].sum / n
		wa[n].c.signal()
		wa[n].sum = 0
	else:
		wa[n].c.wait()
		wa[n].c.signal()
	wa[n].nwait--
	return average
```

Comincia il codice con indice 3, arriva il primo processo che crea il primo elemento di indice 1, il secondo incremeneta l’elemento esistente e si ferma a `else: wa[n].c.wait()` . Il prossimo che arriva, a linea 77 `if n == wa[n].nwait: wa[n].c.signal()`, risveglia il primo che risveglia anche l’altro, in questo modo l’indice di processi attivi diventa 3.

Se uno chiama `nmeet(3)` si ferma, il primo che chiama `nmeet(2)` si ferma, il secondo manderà avanti sé stesso e il primo che ha chiamato `nmeet(2)`. Il secondo che chiama `nmeet(3)` si ferma e il terzo manda avanti gli altri due che hanno chiamato `nmeet(3)`. Chi fa la `signal()` per ultimo viene sospeso nell’`urgent stack`. 

---

Scrivere il monitor `minlenbb` che fornisce le seguenti `procedure entry`:
`void minlenbb.add(objtype obj)
objtype minlenbb.get(int bufnum)`
Il monitor gestisce `N` buffer ognuno dei quali contiene `NELEM` elementi.
La `add()` inserisce `obj` come elemento nel buffer che contiene meno elementi. In caso più buffer abbiano lo stesso numero minimo di elementi viene scelto il buffer di indice minore. La `get()` prende un elemento dal buffer di indice `bufnum`.

```c
monitor minlenbb
q: array N of queue
int tot = 0
cond ok2add             // tot < N * NELEM
cond ok2get[N]          // q[n].len() > 0
p.e. add(obj):
  if tot >= N * NELEM:
    ok2add.wait()
  n = minindex(q)
  q[n].enqueue(obj)
  tot++
  ok2get[n].signal()
p.e. get(n):
	if (q[n].len() == 0)
		ok2get[n].wait()
	tmp = q[n].dequeue()
	tot--
	ok2add.signal()
	return tmp

```

---

Il monitor count bounded `buffer (cbb)` gestisce un buffer limitato di `MAX` elementi.

cbb ha due procedure entry:

`void write(obj_t el)`

`int remove(obj_t el)`

`write()` inserisce un elemento nel buffer. Se vi sono già `MAX` elementi i processi che chiamano `write()` devono attendere in ordine FIFO.

`remove()` deve eliminare dal buffer tutti gli elementi di valore uguale al parametro `el` presenti nel buffer al momento della chiamata. Il valore di ritorno rappresenta il numero di elementi cancellati dal buffer. Se non vi sono elementi restituisce zero.

```c
monitor cbb
 condition ok2write
 buf buffer of obj
   
p.e. write(el)
 if buf.len() >=MAX
   ok2write.wait()
 buf.add(el)
 if buf.len() < MAX
   ok2write.signal()
p.e. remove(el)
  int count = 0
  while buf.get(el) != none:
    count++
  if buf.len() < MAX
	  ok2write.signal()
	return count
```

---

Sia dato un servizio di message passing asincrono broadcast che fornisce due funzioni:
`void absend(msg_type msg)
msg_type abrecv(void)`
I messaggi spediti con `absend()` vengono ricevuti da tutti i processi e `aebrecv()` riceve i messaggi spediti da ogni
mittente. I meessaggi di ogni mittente vengono ricevuti il ordine FIFO.
E’ possibile con il servizio a diffusione implementare un servizio di message passing asincrono senza fare uso di
processi server? Se sì fornire l’implementazione, se no (di)mostrare l’impossibilità.

```c
void asend(msg_t msg, pid_t dest):
  absend(<getpid(), dest, msg>)

msg_t arecv(pid_t sender) // sender puo' essere ANY
   while (msgok = db.get(sender))  != none:
     <snd,dst,msg> = abrecv()
     if (dst == getpid())
      db.add(snd, msg)
  return msgok
```

---

dato msg passsing asynch -> msg passing asynch LIFO

per sapere se sono arrivato alla fine dei messaggi che mi devono arrivare, posso inviare un messaggio a me stesso e usarlo come flag. Il message passing asincrono ha la `receive()` bloccante, se non ci sono messaggi in sospeso si blocca ad aspettare.

dato msgpass asincrono -> msg passing completamente asincrono

```c
// ca: completamente asincrono
void casend(msg_t msg, pid_t dest):
	asend(<getpid(), msg>, dest)
	
// nb: non bloccante
void nbreceive(pid_t sender):
// mando il messaggio TAG a me stesso
	asend(<getpid(), TAG>, getpid())
	while true:
	  <snd, msg> = arecv(ANY)
	  if (snd == getpid() && msg == TAG):
	    break;
	 db.add(snd. msg)
return db.get(sender) --- se non c'e' restituisce NONE
```

---

```c
// ca: completamente asincrono
msg_t casend(msg_t msg, pid_t dest):
	asend(<getpid(), msg>, dest)
	
// nb: non bloccante
msg_t nbreceive(pid_t sender):
// mando il messaggio TAG a me stesso
	asend(<getpid(), TAG>, getpid())
	while true:
	  <snd, msg> = arecv(ANY)
	  if (snd == getpid() && msg == TAG):
	    break;
	 db.add(snd. msg)
	while (msg = db.get(sender)) == NONE:  //get prende l'ultimo
    <snd, msg> = arecv(ANY)
    db.add(snd. msg)
  return msg
```

in questo caso, `get()` è bloccante perché:

- **Attende un Messaggio Specifico:** La condizione del ciclo `while` (`(msg = db.get(sender)) == NONE`) implica che la funzione `nbreceive` non può progredire e ritornare un valore finché non viene trovato un messaggio da parte di un **mittente specifico** (`sender`) nel database (`db`).;
- **Database Inizialmente Vuoto (Potenzialmente):** Se il messaggio desiderato non è immediatamente disponibile nel database (`db`), il programma entra nel ciclo `while`;
- **Blocco con `arecv(ANY)`:** All'interno del ciclo `while`, la chiamata a `<snd, msg> = arecv(ANY)` è una **ricezione bloccante** che attende l'arrivo di *qualsiasi* messaggio al processo corrente. Se non ci sono messaggi da *qualsiasi* mittente, il processo si blocca su `arecv(ANY)`.;
- **Necessità di Arrivo Esterno:** La funzione può terminare il ciclo `while` e ritornare solo quando un messaggio da parte del mittente specificato (`sender`) viene ricevuto tramite **`arecv(ANY)`** e successivamente memorizzato in `db` con `db.add(snd. msg)`, oppure se un messaggio dal mittente era già presente nel `db`. Fino a quel momento, il processo è **costretto ad attendere** l'arrivo di comunicazioni esterne, o la presenza di dati già memorizzati.

`send()` e `receive()` sono due strutture dati separate e in due parti del codice, perché non c’è memoria condivisa.

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di concorrenza e message passing
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/Esercitazioni/nmeet.c|nmeet.c]] — Implementazione C del monitor nmeet con condition variables
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2025-01-15/c2_brdcst.c|c2_brdcst.c]] — Message passing a diffusione broadcast (absend/abrecv)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2025-06-13/c2_nbl.c|c2_nbl.c]] — Message passing non bloccante (nbreceive)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2023-02-15/c2_camess.c|c2_camess.c]] — Message passing completamente asincrono (casend)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-06-21/c2_dispatcher.c|c2_dispatcher.c]] — Dispatcher di messaggi tra processi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2020-02-20/c2_mulsend.c|c2_mulsend.c]] — Invio multiplo di messaggi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-05-18/c2_SAU.c|c2_SAU.c]] — Sistema di sincronizzazione asincrona