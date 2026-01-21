import time
import subprocess
import sys
import os

def run_and_time(script_name):
    print(f"Running {script_name}...")
    start_time = time.time()
    try:
        # Run the script. I commented out prints, so it should be mostly silent.
        # We capture stdout/stderr just to be safe, or we can let it show if there are errors.
        # Given I modified the files to be silent, I'll let it run normally.
        result = subprocess.run([sys.executable, script_name], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running {script_name}: {e}")
        return None
    end_time = time.time()
    return end_time - start_time

if __name__ == "__main__":
    scripts = ["deblur.py", "deblur_opt.py"]
    results = {}
    
    # Ensure train.jpg exists or at least warn? 
    # The scripts check for it.
    
    for script in scripts:
        if not os.path.exists(script):
            print(f"Script {script} not found.")
            continue
            
        duration = run_and_time(script)
        if duration is not None:
            results[script] = duration
            print(f"{script} took {duration:.4f} seconds")
        else:
            print(f"{script} failed.")

    print("\n" + "="*40)
    print("BENCHMARK RESULTS")
    print("="*40)
    for script, duration in results.items():
        print(f"{script:<15}: {duration:.4f} s")
    
    if "deblur.py" in results and "deblur_opt.py" in results:
        t1 = results["deblur.py"]
        t2 = results["deblur_opt.py"]
        diff = t1 - t2
        speedup = t1 / t2 if t2 > 0 else 0
        
        print("-" * 40)
        if diff > 0:
            print(f"deblur_opt.py is faster by {diff:.4f} seconds ({speedup:.2f}x speedup)")
        else:
            print(f"deblur.py is faster by {-diff:.4f} seconds ({t2/t1:.2f}x speedup)")
    print("="*40)
