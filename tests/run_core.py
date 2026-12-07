"""Run generators and core Python/R labs; fail on any nonzero exit."""
import subprocess,sys,shutil
from pathlib import Path
import pandas as pd
def run(*args):
    subprocess.run(args,check=True)
for f in ["generate","generate_sources","generate_experiments","generate_extended"]:
    run(sys.executable,f"data_generator/{f}.py")
d=pd.read_csv("datasets/mmm_weekly.csv")
assert len(d)==832 and not d.duplicated(["week","region"]).any()
assert not d.isna().any().any()
for f in ["00_basics","01_model","02_etl","03_statistics","04_estimate","05_experiment","06_bayes","08_budget"]:
    run(sys.executable,f"python/{f}.py")
    if not shutil.which("Rscript"): raise RuntimeError("Rscript missing")
    run("Rscript",f"R/{f}.R")
a=pd.read_csv("datasets/mmm_rebuilt_python.csv").sort_values(["week","region"]).reset_index(drop=True)
b=pd.read_csv("datasets/mmm_rebuilt_R.csv").sort_values(["week","region"]).reset_index(drop=True)
pd.testing.assert_frame_equal(a,b[a.columns],check_dtype=False,rtol=1e-8)
print("Core checks passed")
