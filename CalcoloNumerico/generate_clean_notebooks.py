import json
import os
import re
import sys
import io
from contextlib import redirect_stdout

def get_display_code(code):
    lines = code.splitlines()
    new_lines = []
    
    for line in lines:
        stripped = line.strip()
        
        # Check if it is a plotting line
        is_plot = False
        if "matplotlib" in line or "QT_QPA" in line or "QT_STYLE" in line:
            is_plot = True
        elif stripped.startswith("plt.") or stripped.startswith("fig,") or stripped.startswith("ax.") or stripped.startswith("ax"):
            is_plot = True
        elif "subplots" in line or "figure(" in line:
            is_plot = True
        elif ".imshow(" in line or ".plot(" in line or ".scatter(" in line or ".grid(" in line:
            is_plot = True
        elif ".legend(" in line or ".set_title(" in line or ".set_xlabel(" in line or ".set_ylabel(" in line:
            is_plot = True
        elif ".axhline(" in line or ".axvline(" in line or ".clabel(" in line or ".semilogy(" in line:
            is_plot = True
        elif "contour" in line or "barh" in line or "text(" in line:
            is_plot = True
        elif ".axis(" in line or ".tight_layout(" in line:
            is_plot = True
        elif "PLOTTING" in line or "GRAFICI" in line or "Visualizzazione" in line:
            is_plot = True
        elif "plt.show()" in line:
            is_plot = True
            
        if is_plot:
            # Comment out the line, preserving indentation
            # Check if already commented
            if not stripped.startswith("#"):
                # Find indentation
                indent = line[:len(line)-len(stripped)]
                new_line = indent + "# " + stripped
                new_lines.append(new_line)
            else:
                new_lines.append(line)
        else:
            new_lines.append(line)
            
    return "\n".join(new_lines)

# Notebook metadata (same as before)
notebook_info = {
    "Homeworks/1": {
        "filename": "Soluzioni_Homework1.ipynb",
        "title": "Soluzioni Homework 1 - Zeri di Funzione",
        "intro": "Risultati numerici dei metodi per la ricerca di zeri (Bisezione, Punto Fisso, Newton).\n",
        "files": [
            ("es1-bisezione.py", "Metodo della Bisezione", "Codice e risultati per la funzione $f(x) = \ln(x+1) - x$."),
            ("es2-punto_fisso.py", "Metodo del Punto Fisso", "Codice e risultati per $f(x) = x^2 - \cos(x)$"),
            ("es3-punto_fisso.py", "Punto Fisso (Caso Critico)", "Analisi di convergenza per $f(x) = \sin(x) - x/2$."),
            ("es4-newton.py", "Metodo di Newton", "Applicazione del metodo di Newton per $f(x) = e^x - 3x$.")
        ]
    },
    "Homeworks/2": {
        "filename": "Soluzioni_Homework2.ipynb",
        "title": "Soluzioni Homework 2 - Ottimizzazione",
        "intro": "Implementazione e risultati del metodo del Gradiente su diverse funzioni test.",
        "files": [
            ("b.py", "Funzione di Rosenbrock", "Minimizzazione della funzione di Rosenbrock."),
            ("c.py", "Funzione Multimodale", "Ricerca dei minimi per la funzione multimodale."),
            ("d.py", "Minimi Quadrati Lineari", "Risoluzione del problema ai minimi quadrati."),
            ("d_stoc.py", "Gradiente Stocastico (SGD)", "Confronto tra GD e SGD."),
            ("f.py", "Funzione Logaritmica", "Minimizzazione della funzione con termini logaritmici.")
        ]
    },
    "Homeworks/3": {
        "filename": "Soluzioni_Homework3.ipynb",
        "title": "Soluzioni Homework 3 - Regressione",
        "intro": "Analisi di regressione su dataset reali (Salary e Bike Sharing).",
        "files": [
            ("simple.py", "Regressione Polinomiale", "Analisi della relazione anni-stipendio."),
            ("multi.py", "Regressione Lineare Multipla", "Feature importance sul dataset bike sharing.")
        ]
    },
    "Homeworks/4": {
        "filename": "Soluzioni_Homework4.ipynb",
        "title": "Soluzioni Homework 4 - Imaging",
        "intro": "Esercizi di elaborazione immagini: compressione e deblurring.",
        "files": [
            ("compress/compress.py", "Compressione SVD", "Analisi dell'errore e compressione al variare dei valori singolari."),
            ("deblur/deblur.py", "Image Deblurring", "Ricostruzione immagini con metodi Naive, Tikhonov e TV.")
        ]
    }
}

current_dir = os.getcwd()
sys.path.append(current_dir)

for base_dir, info in notebook_info.items():
    cells = []
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [f"# {info['title']}\n\n", f"{info['intro']}"]
    })
    
    for filename, ex_title, ex_desc in info['files']:
        file_path = os.path.join(base_dir, filename)
        
        if not os.path.exists(file_path):
            print(f"Skipping missing file: {file_path}")
            continue
            
        with open(file_path, 'r') as f:
            original_code = f.read()
            
        # 1. Execution for output (using original code)
        output_text = ""
        try:
            script_dir = os.path.dirname(os.path.abspath(file_path))
            os.chdir(script_dir)
            if script_dir not in sys.path:
                sys.path.append(script_dir)

            f_capture = io.StringIO()
            with redirect_stdout(f_capture):
                # Use a fresh env for each script to avoid pollution
                exec(original_code, {'__name__': '__main__'}) # Changed cleaned_code to original_code
            output_text = f_capture.getvalue()
            
        except Exception as e:
            output_text = f"Error during execution: {e}"
            print(f"Error executing {filename}: {e}")
        finally:
            os.chdir(current_dir)

        # 2. Prepare Display Code (comment out plotting)
        display_code = get_display_code(original_code)

        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"### {ex_title}\n", f"{ex_desc}"]
        })
        
        cells.append({
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [
                {
                    "name": "stdout",
                    "output_type": "stream",
                    "text": output_text.splitlines(True)
                }
            ],
            "source": display_code.splitlines(True)
        })

    out_file = os.path.join(base_dir, info['filename'])
    with open(out_file, 'w') as f:
        json.dump({
            "cells": cells,
            "metadata": {
                "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                "language_info": {"name": "python", "version": "3.8.5"}
            },
            "nbformat": 4,
            "nbformat_minor": 4
        }, f, indent=1)
    
    print(f"Generated {out_file}")

print("Done.")