"""
Document organizer – store certificates, papers, offer letters, etc.
Files live under data/files/ and can be linked from resume sections
(especially certificates).
"""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import List, Optional, Union


class DocStore:
    """Simple filesystem-backed document store."""

    def __init__(self, root: Union[str, Path] = "data/files"):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def _safe_name(self, original: str) -> str:
        stem = Path(original).stem
        suffix = Path(original).suffix.lower() or ".pdf"
        safe = "".join(c if c.isalnum() or c in "-_." else "_" for c in stem)[:80]
        return f"{safe}{suffix}"

    def store(self, source: Union[str, Path], preferred_name: str | None = None, overwrite: bool = False) -> str:
        """Copy a file into the store. Returns the relative filename."""
        source = Path(source)
        if not source.is_file():
            raise FileNotFoundError(source)

        name = preferred_name or self._safe_name(source.name)
        dest = self.root / name
        if dest.exists() and not overwrite:
            return name
        shutil.copy2(source, dest)
        return name

    def path_for(self, name: str) -> Optional[Path]:
        if not name:
            return None
        p = self.root / name
        return p if p.is_file() else None

    def exists(self, name: str) -> bool:
        return self.path_for(name) is not None

    def list_files(self) -> List[str]:
        return sorted(p.name for p in self.root.iterdir() if p.is_file())

    def remove(self, name: str) -> bool:
        p = self.path_for(name)
        if p:
            p.unlink()
            return True
        return False

    def open_bytes(self, name: str) -> bytes:
        p = self.path_for(name)
        if not p:
            raise FileNotFoundError(name)
        return p.read_bytes()
