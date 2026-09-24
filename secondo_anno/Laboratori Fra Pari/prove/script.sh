#!/bin/bash
echo "Reading programs"
PROG=$(ls -d /bin/*)
NUM=$(echo "$PROG" | grep ca | wc -l)
echo "Numero di programmi che iniziano con ca è $NUM"
