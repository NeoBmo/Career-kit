#!/usr/bin/env python3
"""Cuenta las páginas de un PDF a partir del log de XeLaTeX.

Uso: py -m scripts.page_count builds/<persona>/out/cv-....buildlog

Imprime el número de páginas. Si el log no trae la línea «Output written on»,
no imprime nada y sale con 0: build.sh lo usa para avisar, no para fallar.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

PAGES_RE = re.compile(r"Output written on .*? \((\d+) pages?[,)]")


def pages_from_log(text: str) -> int | None:
    """Devuelve el número de páginas del log, o None si no encuentra la línea."""
    # XeLaTeX parte las líneas del log a 79 caracteres, incluso dentro de una palabra:
    # con un nombre de archivo largo, «(3 pages)» queda en dos líneas.
    match = PAGES_RE.search(text.replace("\n", ""))
    return int(match.group(1)) if match else None


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Uso: py -m scripts.page_count <buildlog>", file=sys.stderr)
        return 2
    try:
        log = Path(args[0]).read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        print(f"No se pudo leer {args[0]}: {error}", file=sys.stderr)
        return 2
    pages = pages_from_log(log)
    if pages is not None:
        print(pages)
    return 0


if __name__ == "__main__":
    sys.exit(main())
