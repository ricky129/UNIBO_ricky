# Object Oriented Software
Entità con una certa responsabilità che comunicano tra di loro scambiandosi dei messaggi.
1. concept modeling
2. analysis
3. design
4. programming
# Design Pattern
## Factory Method
Creare oggetti senza specificare la classe perché in una certa situazione non la si può anticipare. Nascondere e non dare al programmatore la possibilità di scegliere cosa deve fare ma dare delle configurazioni predefinite. Serve soprattutto quando l'informazione di cui ho necessità per creare l'oggetto è un'informazione di cui ho disposizione solo a runtime.
## Prototype
permette di creare un oggetto identico a quello che stiamo per creare, una specie di fork. Creo l'oggetto copiandolo, evitando la dipendenza da classi, aggiungendo attributi a runtime.
Il clone aumenta il rischio di bug perché creo oggetti che non appartengono a nessuna classe scritta, ma solo a una creata a runtime, quindi non posso fare debug e altre cose.
