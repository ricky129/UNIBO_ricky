[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```bash
#!/bin/bash

/*
problema: non posso aggiungere in nessun modo il percorso di
un file al suo nome perché contiene gli / e non possono essere
usati per i nomi. da pensare a un\'alternativa.
*/


trashPath=".local/share/Trash/files.bak/"
filename=$(basename "")

function prefixPath() {
  FILE_PATH = `$2`
  DIR_PATH = $(dirname "$FILE_PATH")
  FILENAME=$(basename "$FILE_PATH")
  ESCAPED_PATH = $(echo "$DIR_PATH" | sed 's/\//\\\\/g')
  NEW_FILENAME="$ESCAPED_PATH\\$FILENAME"
  mv "$FILE_PATH" "$NEW_FILENAME"
  echo "Renamed $FILE_PATH to $(dirname "$FILE_PATH")/$NEW_FILENAME";
}

echo "Usage: `basename $0` option"
case "$1" in
  L) echo `ls $trashPath` ;;
  P) rm -rf $trashPath ;;
  R) if [-z "$2"]
  then
    // estrai il percorso dal file
    ???
    ;;
  "") if [ "$2" | cut -c1-1 -eq "/"]
  then
  // è un percorso assoluto
  prefixPath "$2"
  else
    // è relativo
    ABSOLUTE_PATH = $(readlink -f "$2")
    prefixPath "$ABSOLUTE_PATH"
  esac

end

```
