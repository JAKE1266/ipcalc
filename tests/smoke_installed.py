import importlib.metadata as metadata
import json
import os
import subprocess
import sys
from pathlib import Path

from ipcalc._vendor import cjktable
import ipcalc


dist = metadata.distribution("ipcalc")
assert dist.version == "1.0.2" == ipcalc.__version__
assert dist.metadata["Requires-Python"] == ">=3.9"
assert dist.metadata.get_all("Requires-Dist") is None
files = {str(item).replace("\\", "/") for item in dist.files or []}
top_levels = {
    name.split("/", 1)[0] for name in files
    if not name.endswith("/")
    and not name.split("/", 1)[0].endswith(".dist-info")
    and not name.startswith("../")
}
assert top_levels == {"ipcalc"}, top_levels
assert "ipcalc/_vendor/cjktable/core.py" in files
assert "ipcalc/_vendor/cjktable/LICENSE" in files
for module in (ipcalc, cjktable):
    assert "site-packages" in Path(module.__file__).resolve().parts, module.__file__
entry_name = next(name for name in files if name.endswith("entry_points.txt"))
entry_points = dist.locate_file(entry_name).read_text(encoding="utf-8")
assert "ipcalc = ipcalc.cli:main" in entry_points

executable_name = "ipcalc.exe" if os.name == "nt" else "ipcalc"
root = Path(sys.executable).parent
candidates = [root / executable_name, root / "Scripts" / executable_name]
executable = next((path for path in candidates if path.is_file()), None)
assert executable is not None, candidates

env = os.environ.copy()
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
env["PYTHONPATH"] = ""


def run(*args, expected=0):
    result = subprocess.run(
        args, env=env, capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == expected, result.stderr
    return result


assert run(sys.executable, "-m", "ipcalc", "--version").stdout.strip() == "ipcalc 1.0.2"
assert run(str(executable), "--version").stdout.strip() == "ipcalc 1.0.2"
assert "零依赖" in run(sys.executable, "-m", "ipcalc", "--help").stdout

report = run(sys.executable, "-m", "ipcalc", "192.168.1.0/24").stdout
for marker in ("网络地址", "广播地址", "可用主机", "254", "192.168.1.255"):
    assert marker in report
payload = json.loads(run(
    sys.executable, "-m", "ipcalc", "192.168.1.0/24", "--json",
).stdout)
assert payload["usable_hosts"] == 254
assert payload["prefix"] == 24
ipv6 = json.loads(run(
    sys.executable, "-m", "ipcalc", "2001:db8::/32", "--json",
).stdout)
assert ipv6["version"] == 6
run(str(executable), "192.168.1.0/24", "--json")
invalid = run(sys.executable, "-m", "ipcalc", "not-a-network", expected=1)
assert "错误" in invalid.stderr

print("ipcalc 1.0.2 installed smoke OK")
