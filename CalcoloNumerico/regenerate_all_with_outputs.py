import json
import subprocess
import os
import re
import glob

# Define the base directory for homeworks
HOMEWORKS_BASE_DIR = "Homeworks"

def capture_script_output(script_full_path):
    """Executes a Python script and captures its stdout."""
    script_dir = os.path.dirname(script_full_path)
    script_name = os.path.basename(script_full_path)

    # Change to the script's directory for execution to handle relative paths within scripts
    original_cwd = os.getcwd()
    os.chdir(script_dir)

    try:
        python_executable = "/home/ricky/anaconda3/envs/CN24/bin/python"
        
        process = subprocess.run(
            [python_executable, script_name],
            capture_output=True,
            text=True,
            check=False, # Do not raise CalledProcessError, capture output anyway
            encoding='utf-8'
        )
        
        stdout_output = process.stdout
        stderr_output = process.stderr
        
        # If there was an error, prepend it to stdout for clarity in notebook
        if process.returncode != 0:
            stdout_output = f"SCRIPT FAILED (Exit Code: {process.returncode}):\n" + stdout_output
            if stderr_output:
                stdout_output += f"STDERR:\n{stderr_output}"
        
        return stdout_output
    except Exception as e:
        return f"AN UNEXPECTED ERROR OCCURRED during script execution: {str(e)}"
    finally:
        os.chdir(original_cwd) # Always restore original CWD

def create_notebook_with_outputs(homework_num, exercises_data):
    """Creates a notebook with code and captured text output for a given homework."""
    notebook_path = os.path.join(HOMEWORKS_BASE_DIR, str(homework_num), f"Soluzioni_Homework{homework_num}.ipynb")
    cells = []
    
    # Header
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [f"# Soluzioni Homework {homework_num}"]
    })

    for ex_title, data in exercises_data.items():
        # Markdown description
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"## {ex_title}\n", data['description']]
        })
        
        script_full_path = data['script_path']
        
        # Read the full code from the file
        with open(script_full_path, 'r', encoding='utf-8') as f:
            code_content = f.read()

        # Capture its output
        output_text = capture_script_output(script_full_path)
        
        # Code cell
        code_cell = {
            "cell_type": "code",
            "execution_count": None, # Will be set by Jupyter on execution
            "metadata": {},
            "outputs": [{
                "name": "stdout",
                "output_type": "stream",
                "text": output_text.splitlines(True)
            }],
            "source": code_content.splitlines(True)
        }
        cells.append(code_cell)
        
        # Comment on results
        cells.append({"cell_type": "markdown", "metadata": {}, "source": [f"### Commento ai Risultati\n", data['comment']]})

    # Assemble and write notebook
    notebook = {
        "cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 4
    }
    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=1)
    print(f"Generated notebook for Homework {homework_num}")

def clean_py_file_comments(filepath):
    """Strips comments and docstrings from a Python file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove multi-line docstrings """...""" and "''...''"
        content = re.sub(r'"""[\s\S]*?"""', '', content)
        content = re.sub(r"'''[\s\S]*?'''", '', content)
        
        # Remove single-line # comments
        lines = content.split('\n')
        cleaned_lines = [re.sub(r'\s*#.*$', '', line) for line in lines]
        
        # Re-assemble and clean up whitespace
        cleaned_content = '\n'.join(cleaned_lines)
        cleaned_content = re.sub(r'\n\s*\n', '\n\n', cleaned_content).strip()

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(cleaned_content)
    except Exception as e:
        print(f"Could not clean {filepath}: {e}")

# --- DATA FOR ALL HOMEWORKS ---

# Homework 1 Data
hm1_exercises_data = {
    "Esercizio 1: Bisezione": {
        "description": r"Implementazione del metodo della bisezione per trovare zeri di funzione. Si testa la funzione $f(x) = \ln(x+1) - x$.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "1", "es1-bisezione.py"),
        "comment": "L'output mostra i risultati del metodo della bisezione su diversi intervalli. Viene stampato un avviso quando la condizione di cambio di segno agli estremi non è soddisfatta, indicando una potenziale non conformità con le assunzioni del metodo."
    },
    "Esercizio 2: Punto Fisso": {
        "description": r"Implementazione del metodo del punto fisso per trovare zeri di funzione. Si testa la funzione $f(x) = x^2 - \cos(x)$ con $g(x) = \sqrt{\cos(x)}$.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "1", "es2-punto_fisso.py"),
        "comment": "L'output mostra la convergenza del metodo del punto fisso per la funzione data, partendo da diversi punti iniziali. Si può osservare il numero di iterazioni e l'errore finale per ogni test."
    },
    "Esercizio 3: Punto Fisso (Caso Critico)": {
        "description": r"Analisi di un caso di punto fisso con la funzione $f(x) = \sin(x) - x/2$ e $g(x) = 2\sin(x)$, dove la convergenza non è garantita globalmente.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "1", "es3-punto_fisso.py"),
        "comment": "L'output evidenzia come, in un caso critico per il metodo del punto fisso, la convergenza possa variare significativamente a seconda del punto iniziale, con alcuni test che convergono e altri che mostrano un comportamento non ideale."
    },
    "Esercizio 4: Newton": {
        "description": r"Implementazione del metodo di Newton per trovare zeri di funzione. Si testa la funzione $f(x) = e^x - 3x$.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "1", "es4-newton.py"),
        "comment": "L'output mostra la rapida convergenza del metodo di Newton per la funzione data. Si noti il basso numero di iterazioni necessarie per raggiungere la tolleranza desiderata, tipico della convergenza quadratica."
    }
}

# Homework 2 Data
hm2_exercises_data = {
    "Esercizio (b): Rosenbrock": {
        "description": r"Analisi del metodo del gradiente sulla funzione di Rosenbrock, un classico problema di ottimizzazione non convesso.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "2", "b.py"),
        "comment": "La tabella riassume i risultati del Gradient Descent sulla funzione di Rosenbrock al variare del passo alpha e del punto iniziale. Evidenzia come un passo troppo grande possa portare a divergenza e come la convergenza sia più lenta per questa funzione mal condizionata."
    },
    "Esercizio (c): Multimodale": {
        "description": r"Analisi del metodo del gradiente su una funzione multimodale con più minimi locali.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "2", "c.py"),
        "comment": "L'output mostra come i diversi punti iniziali e valori di alpha influenzano il raggiungimento dei minimi locali. Si osserva che il Gradient Descent può rimanere intrappolato in un minimo locale a seconda della configurazione."
    },
    "Esercizio (d): Minimi Quadrati Lineari": {
        "description": r"Risoluzione di un problema ai minimi quadrati lineari utilizzando il metodo del gradiente con una matrice di Vandermonde.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "2", "d.py"),
        "comment": "L'output presenta i risultati del Gradient Descent per la soluzione di un problema di minimi quadrati lineari. Vengono mostrate le iterazioni necessarie e l'errore finale per diversi valori di alpha e punti iniziali."
    },
    "Esercizio (d): Gradiente Stocastico (SGD)": {
        "description": r"Confronto tra Gradient Descent (GD) e Stochastic Gradient Descent (SGD) per il problema ai minimi quadrati.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "2", "d_stoc.py"),
        "comment": "L'output confronta le performance di GD (Full Batch) e SGD con diverse dimensioni del minibatch. Si nota che SGD, pur essendo più 'rumoroso', può raggiungere soluzioni simili con un numero maggiore di passi ma potenzialmente più velocemente in termini di tempo di calcolo complessivo."
    },
    "Esercizio (f): Funzione Logaritmica": {
        "description": r"Minimizzazione di una funzione con termini logaritmici che impongono vincoli impliciti sulle variabili.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "2", "f.py"),
        "comment": "L'output mostra i risultati del Gradient Descent per la funzione logaritmica. Si osservano le iterazioni e l'errore finale per diversi parametri, indicando la stabilità del metodo anche con vincoli impliciti."
    }
}

# Homework 3 Data
hm3_exercises_data = {
    "Esercizio (d): Regressione Polinomiale": {
        "description": r"Regressione polinomiale per modellare la relazione tra anni di esperienza e stipendio.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "3", "simple.py"),
        "comment": "L'output mostra il residuo per diversi gradi del polinomio. Si nota come il residuo diminuisca all'aumentare del grado, ma è importante bilanciare l'accuratezza del fit con il rischio di overfitting per gradi elevati."
    },
    "Esercizio (d): Regressione Lineare Multipla e Feature Importance": {
        "description": r"Analisi di regressione lineare multipla per prevedere il numero di noleggi di biciclette e determinare l'importanza delle feature.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "3", "multi.py"),
        "comment": "L'output fornisce i coefficienti del modello completo, le metriche (MSE, R²) e una classifica delle feature per importanza, basata sul calo di R² quando una feature viene rimossa. Si evidenzia quale feature ha il maggiore impatto predittivo."
    }
}

# Homework 4 Data
hm4_exercises_data = {
    "Esercizio 1: Compressione Immagini con SVD": {
        "description": r"Utilizzo della Decomposizione a Valori Singolari (SVD) per la compressione di immagini, analizzando il trade-off tra errore di ricostruzione e fattore di compressione.",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "4", "compress", "compress.py"),
        "comment": "L'output mostra le dimensioni dell'immagine, il suo rango e i primi valori singolari. La tabella riassume l'errore relativo e il fattore di compressione per diversi valori di 'p', illustrando il concetto di trade-off errore-compressione."
    },
    "Esercizio 2: Deblurring": {
        "description": r"Deblurring di un'immagine corrotta da blur e rumore utilizzando soluzioni naive, Tikhonov e Total Variation (TV).",
        "script_path": os.path.join(HOMEWORKS_BASE_DIR, "4", "deblur", "deblur.py"),
        "comment": "L'output finale è una tabella riassuntiva che confronta le metriche di performance (ER, PSNR, SSIM) per i metodi Naive, Tikhonov con DP/GT, TV con GT) in diversi scenari di rumore e blur. Dimostra come i metodi regolarizzati migliorino significativamente la ricostruzione rispetto alla soluzione naive."
    }
}

# --- Main script execution ---
if __name__ == "__main__":
    # Ensure current working directory is the project root for script execution
    # This assumes the script is run from the 'CalcoloNumerico' directory.
    original_cwd = os.getcwd()
    
    # Store all Python files to revert their plt.show state after processing
    py_files_to_process = []
    
    # Process Homework 1
    create_notebook_with_outputs(1, hm1_exercises_data)
    py_files_to_process.extend([data['script_path'] for data in hm1_exercises_data.values()])

    # Process Homework 2
    create_notebook_with_outputs(2, hm2_exercises_data)
    py_files_to_process.extend([data['script_path'] for data in hm2_exercises_data.values()])

    # Process Homework 3
    create_notebook_with_outputs(3, hm3_exercises_data)
    py_files_to_process.extend([data['script_path'] for data in hm3_exercises_data.values()])

    # Process Homework 4
    create_notebook_with_outputs(4, hm4_exercises_data)
    py_files_to_process.extend([data['script_path'] for data in hm4_exercises_data.values()])
    
    # Ensure plt.show() is commented out and comments are cleaned in final .py files
    for filepath in set(py_files_to_process): # Use set to avoid duplicates if any
        if "venv" not in filepath and "pycache" not in filepath and ".old" not in filepath:
            # First, ensure plt.show() is commented out
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            content = content.replace('plt.show()', '# plt.show()')
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            # Then clean all comments
            clean_py_file_comments(filepath)

    print("\nAll notebooks have been regenerated with text outputs and comments cleaned from source files.")
    os.chdir(original_cwd) # Restore original CWD