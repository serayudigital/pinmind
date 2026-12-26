import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(REPO, "tools")


def run_tool(name, text, *args):
    with tempfile.NamedTemporaryFile("w", suffix=".txt",
                                     delete=False, encoding="utf-8") as f:
        f.write(text)
        path = f.name
    try:
        proc = subprocess.run(
            [sys.executable, os.path.join(TOOLS, name), path, *args],
            capture_output=True, text=True, timeout=30)
        return proc.returncode, proc.stdout, proc.stderr
    finally:
        os.unlink(path)


def import_tool(name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(TOOLS, name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
