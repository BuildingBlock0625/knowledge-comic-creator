#!/usr/bin/env python3
import importlib
import json
import os
import shutil
import subprocess


def can_import(module_name, import_name=None):
    try:
        importlib.import_module(import_name or module_name)
        return True
    except ImportError:
        return False


def command_ready(command):
    path = shutil.which(command)
    if not path:
        return False
    try:
        subprocess.run([command, "--help"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
        return True
    except Exception:
        return False


root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
caps = {
    "python3_ready": shutil.which("python3") is not None,
    "lark_cli_ready": command_ready("lark-cli"),
    "antigravity_ready": command_ready("antigravity"),
    "PIL": can_import("PIL", "PIL.Image"),
    "reportlab": can_import("reportlab"),
    "matplotlib": can_import("matplotlib"),
    "scripts/merge_to_pdf.py": os.path.isfile(os.path.join(root, "scripts", "merge_to_pdf.py")),
    "scripts/run_antigravity_image.py": os.path.isfile(os.path.join(root, "scripts", "run_antigravity_image.py")),
}
caps["pdf_ready"] = caps["scripts/merge_to_pdf.py"] and any(caps[name] for name in ["PIL", "reportlab", "matplotlib"])

print("ENV_CAPS:", json.dumps(caps, ensure_ascii=False, sort_keys=True))
