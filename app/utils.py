
import os, re
from typing import List, Tuple

FILE_BLOCK_RE = re.compile(
    r"<file\s+path=\"(?P<path>[^\"]+)\">\s*(?P<code>.*?)\s*</file>",
    re.DOTALL | re.IGNORECASE
)

def extract_files(llm_text: str) -> List[Tuple[str, str]]:
    return [(m.group("path"), m.group("code")) for m in FILE_BLOCK_RE.finditer(llm_text)]

def write_output_files(domain: str, files: List[Tuple[str,str]], outputs_root: str = "outputs") -> str:
    domain = domain.lower().replace(" ", "_")
    base_dir = os.path.join(outputs_root, domain)
    os.makedirs(base_dir, exist_ok=True)
    written = []
    for rel_path, code in files:
        safe_rel = rel_path.lstrip("/\\")
        out_path = os.path.join(base_dir, safe_rel)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(code.strip() + "\n")
        written.append(out_path)
    with open(os.path.join(base_dir, "_files.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(written))
    return base_dir
