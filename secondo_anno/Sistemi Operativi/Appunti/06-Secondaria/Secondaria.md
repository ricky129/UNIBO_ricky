# Dispositivi a blocchi/caratteri
## Interfaccia di comunicazione a blocchi
+ i dati vengono letti/scritti a blocchi (tipicamente 512-1024 byte)
+ raw l/O
+ operazioni di read, write, seek per blocchi
+ (accesso tramite file system)
+ operazioni di read, write, seek su file
+ E uno “strato” superiore.... Il driver fornisce solo accesso raw
+ accesso tramite memory-mapped I/O
+ il contenuto di un file viene mappato in memoria
+ accesso tramite istruzioni di load/store del processore
## Interfaccia di comunicazione a caratteri
+ i dati vengono letti/scritti un carattere alla volta
+ raw I/O
+ operazioni di get/put di un singolo carattere
+ bufferizzazione
+ lettura/scrittura di “una linea alla volta”
# Tecniche di gestione dei dispositivi I/O
## Buffering
- gestire una differenza di velocità tra il produttore e il consumatore;
- per implementare la semantica di copia delle operazioni I/O.
## Caching
- è differente dal buffering perché nel buffer si trova l'unica istanza di un'informazione, mentre la cache mantiene la copia di un'informazione.
## Spool
- è un buffer che mantiene output per un dispositivo che non può accettare flussi di dati distinti.
