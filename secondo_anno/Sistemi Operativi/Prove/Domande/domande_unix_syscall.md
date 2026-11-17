*** valore di ritorno, errno e gestione degli errori,

*** gestione processi/esecuzione
Come viene identificato un processo?
A cosa serve la syscall getppid?
Come viene creato un processo in UNIX
Quale effetto ha la syscall fork?
Come termina un processo UNIX?
Quale è lo scopo della syscall wait (o waitpid)?
Cosa succede alla terminazione di un processo orfano?
Cosa sono i prcessi zombie e perché esistono?
COme si lancia l'esecuzione di programmi? La syscall execve e tutte
le funzioni sorelle nella libreria C: exec*

*** gestione file system
cosa è la current working directory? chdir/getcwd
creazione e cancellazione di directory mkdir/rmdir
quali sono e come funzionano le syscall per creare link fisici e simbolici?
readlink: la system call per "vedere" il target di un link simbolico
la "cancellazione" di un file in UNIX: qual è la particolarità della syscall unlink?
perché c'è anche la syscall rename? non è equivalente a link(vecchio, nuovo)+unlink(vecchio)?
La system call per leggere le informazioni dei file: stat
Creare file speciali: mknod
cambiare i permessi di un file: chmod
cambiare il proprietario/gruppo di un file: chown
access: controllo a priori se una operazione su un file è permessa: perché questa system call è deprecata?
Quale è lo scopo della system call umask?
aggiungere/togliere sottoalberi al file system: mount/umount2
cambiare l'ampiezza di un file: truncate. 
La system call scomoda e per ottenere la lista dei file di una directory: getdents.
Cambiare i tempi dei file: utime
Le varianti 'l-' delle syscall: lstat, lchown, lchmod
le varianti con suffisso -at: mkdirat, mknodat, fchownat, fchmodat, fstatat, unlinkat, linkat, symlinkat, renameat, faccessat...

*** gestione file
La syscall open, come funziona e perché può avere 2 o 3 parametri?
duplicazione di file system: dup/dup2/dup3. ridirezione
Cosa succede ai file aperti quando un processo esegue una fork?
Cosa succede ai file aperti quando un processo esegue una exec?
Scopo della syscall close.
Qual è l'uso delle syscall read e write?
Come vengono gestiti i buffer multipli di readv e writev.
COme funzionano pread e pwrite e che senso hanno nei programmi multithread
Qual è il funzionamento di lseek? Come vengono gestiti le lseek oltre la fine del file?
Quali flag possono essere gestiti con fcntl?
Funzioni specifiche dei file speciali (device): uso della syscall ioctl.
Le varianti 'f-' delle syscall di gestione del file system: fstat, fchown, fchmod, ftruncate, fchdir
(l'opzione O_PATH di open)
le varianti con suffisso -at: openat

*** gestione utenti

UNIX prevede 3 tipi di utente e di gruppo: reale, effettivo e salvato: perché?
getuid, setuid, getgid, setgid, geteuid, seteuid, getreiud, setreuid, getresuid, setresuid, getresgid, setresgid, getgroups, setgroups

*** segnali
LE syscall kill e signal hanno nomi fuorvianti: cosa fanno?
Sigaction è più flessibile di signal. Cosa permette in più?
Le funzioni di gestione dei segnali. 
Cosa sono le funzioni signal-safe? Perché esistono funzioni unsafe?
La definizione di insiemi di segnali sigsetops
Mascheramento e attesa di segnali (sigsuspend, sigprocmask, sigpending)

*** comunicazione fra processi (locali)
pipe
named pipe
(unix sockets)

*** attesa di eventi
ieri: select, pselect
oggi: poll, ppoll
domani epoll (solo linux).

*** Networking: BErkeley sockets
socket, bind, listen, accept, connect, sendto, recvfrom, sendmsg, recvmsg, sengmmsg, recvmmsg, shutdown, getsockname, getpeername, socketpair, getsockopt, setsockopt

*** altre syscall:
gestione del tempo: time, gettimeofday, settimeofday, nanosleep, setitimer, getitimer
memory mapping: mmap, mremap, munmap
usi speciali di file descriptor: eventfd, signalfd, pidfd, timerfd...
gurdie sul file system: inotify