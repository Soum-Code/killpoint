"""Pack this repo's code into one private Kaggle script and start it on a free T4 x2.

Usage: python evals/kaggle_push.py <kaggle username> <seeds> <task limit>
"""

import base64
import io
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).parents[1]
# One list per GPU. The first model in a list that passes the no-crash gate is used.
# This is round 2. Round 1 was qwen2.5:7b-instruct (passed) and llama3.1:8b, mistral-nemo:12b, granite3.3:8b, hermes3:8b (all failed).
MODELS = (["ministral-3:14b", "ministral-3:8b"], ["qwen2.5:14b-instruct"])
SCRIPT = """
import base64, io, os, subprocess, sys, time, urllib.request, zipfile
os.makedirs("/tmp/kp", exist_ok=True)
zipfile.ZipFile(io.BytesIO(base64.b64decode("{blob}"))).extractall("/tmp/kp")
sh = lambda c: subprocess.run(c, shell=True, check=True)
sh("nvidia-smi -L; (apt-get update -qq && apt-get install -y -qq zstd) >/dev/null 2>&1")
sh("curl -fsSL https://ollama.com/install.sh | sh > /tmp/install.log 2>&1 || (tail -20 /tmp/install.log; exit 1)")
sh("ollama --version; " + sys.executable + " -m pip install -q fastapi uvicorn")
jobs = []
for i, names in enumerate({models}):
    port = 11434 + i
    env = dict(os.environ, OLLAMA_HOST=f"127.0.0.1:{{port}}", CUDA_VISIBLE_DEVICES=str(i), OLLAMA_NUM_PARALLEL="4",
               OLLAMA_CONTEXT_LENGTH="4096", OLLAMA_KEEP_ALIVE="-1", PYTHONPATH="/tmp/kp/src")
    subprocess.Popen(["ollama", "serve"], env=env, stdout=open(f"/kaggle/working/ollama{{i}}.log", "w"), stderr=subprocess.STDOUT)
    for _ in range(60):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{{port}}", timeout=2); break
        except OSError:
            time.sleep(1)
    for name in names:
        subprocess.run(["ollama", "pull", name], env=env, check=True, stderr=subprocess.DEVNULL)
    subprocess.run(["ollama", "list"], env=env)
    jobs.append(subprocess.Popen([sys.executable, "/tmp/kp/evals/live.py", f"http://127.0.0.1:{{port}}/v1", ",".join(names),
                                  "/kaggle/working/live", "{seeds}", "4", "{limit}"], env=env))
sys.exit(any([p.wait() for p in jobs]))
"""


def main(user: str, seeds: str, limit: str) -> None:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for p in [*(ROOT / "src/killpoint").glob("*.*"), ROOT / "evals/live.py"]:
            z.write(p, p.relative_to(ROOT).as_posix())
    blob = base64.b64encode(buf.getvalue()).decode()
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "run.py").write_text(
            SCRIPT.format(blob=blob, models=MODELS, seeds=seeds, limit=limit), "utf-8"
        )
        meta = {
            "id": f"{user}/killpoint-live",
            "title": "killpoint-live",
            "code_file": "run.py",
            "language": "python",
            "kernel_type": "script",
            "is_private": True,
            "enable_gpu": True,
            "enable_internet": True,
        }
        (Path(d) / "kernel-metadata.json").write_text(json.dumps(meta), "utf-8")
        subprocess.run(["kaggle", "kernels", "push", "-p", d, "--accelerator", "NvidiaTeslaT4"], check=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
