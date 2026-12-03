"""Variabili per mkdocs-macros: {{ guide_updated }} = data (ISO) dell'ultimo commit che
ha toccato docs/ o mkdocs.yml; se git non è disponibile, data di build."""
import datetime
import subprocess


def define_env(env):
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", "docs", "mkdocs.yml"],
            capture_output=True, text=True, check=True, cwd=env.project_dir,
        ).stdout.strip()
    except Exception:
        out = ""
    env.variables["guide_updated"] = out or datetime.date.today().isoformat()
