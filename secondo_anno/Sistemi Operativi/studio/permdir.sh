#!/bin/bash
target_dir="${1:-.}"
if [ ! -d "$target_dir" ]; then
	echo "Errore: $target_dir non è una directory valida" >&2 
	exit 1 
fi
find "$target_dir" -maxdepth 1 -type f | while read -r filepath; do
	perms=$(ls -l "$filepath" | awk '{print $1}')
	filename=$(basename "$filepath")
	abs_path=$(readlink -f "$filepath") 
	mkdir -p "$perms"
	ln -sf "$abs_path" "$perms/$filename"
done
