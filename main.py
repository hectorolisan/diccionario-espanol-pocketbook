#!/usr/bin/env python3

import gc
import html
import re
import sys

from datetime import datetime, timezone
from pathlib import Path
from rich.markup import escape

from decorators import console, handle_errors, print_styled
from src.sdic import Reader, read_tsv, write

ROOT = Path(__file__).resolve().parent
SOURCES_DIR = ROOT / "sources"
LANG_DIR = ROOT / "data" / "lang_es_v2"
OUTPUT_DIR = ROOT / "output"
DIC_PATH = OUTPUT_DIR / f"Espanol_Wikcionario_{datetime.now(timezone.utc):%Y_%m}.dic"


def to_markup(body: str) -> str:
    """Convierte el HTML de una ficha en marcado de rich."""
    # escapar primero: los corchetes de una definición son texto, no marcado de rich
    text = re.sub(r"<[bh]r/>", "\n", escape(body))
    text = re.sub(r"<(/?[bi])>", r"[\1]", text)
    return html.unescape(text)


@handle_errors("Error al generar el diccionario")
def build(sources_dir: Path = SOURCES_DIR) -> None:
    """Descarga las fuentes y genera el diccionario .dic."""
    # solo hacen falta aquí: así find y dump arrancan antes
    from src.build_dic import build_tsv
    from src.download import download_sources

    download_sources(sources_dir=sources_dir)

    # millones de objetos vivos y sin ciclos: el recolector solo los repasa una y otra vez
    gc.disable()

    tsv_path = sources_dir / "diccionario.tsv"
    build_tsv(sources_dir, tsv_path)

    OUTPUT_DIR.mkdir(exist_ok=True)
    entries, _ = write(read_tsv(tsv_path), DIC_PATH, LANG_DIR)
    print_styled(
        message=f"✓ Diccionario guardado en: {DIC_PATH.relative_to(ROOT)} ({entries} entradas)\n",
        color="green"
    )


@handle_errors("Error al consultar el diccionario")
def find(dic_path: Path, words: list[str]) -> None:
    """Muestra la ficha de cada palabra."""
    reader = Reader(dic_path)
    for word in words:
        hits = reader.find(word)
        if not hits:
            print_styled(message=f"Sin resultados: {escape(word)}\n", color="yellow")
            continue
        console.print(to_markup(hits[0][1]) + "\n", highlight=False)


@handle_errors("Error al volcar el diccionario")
def dump(dic_path: Path, tsv_path: Path) -> None:
    """Vuelca el diccionario a un archivo TSV."""
    with tsv_path.open("w", encoding="utf-8") as out:
        for word, body in Reader(dic_path):
            out.write(f"{word}\t{body}\n")
    print_styled(message=f"✓ TSV guardado en: {escape(str(tsv_path))}\n", color="green")


def main() -> None:
    """Función principal que maneja la ejecución del script."""
    # al redirigir la salida, Windows usa una codificación sin estos caracteres
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    command, *args = sys.argv[1:] or [""]
    # el .dic, opcional, va antes que las palabras
    # por defecto, el más reciente: con año_mes, el orden alfabético es el de fecha
    dic_path = max(OUTPUT_DIR.glob("Espanol_Wikcionario_*.dic"), default=DIC_PATH)
    if command in ("find", "dump") and args and args[0].endswith(".dic"):
        dic_path = Path(args.pop(0))

    if command == "build" and len(args) <= 1:
        build(*map(Path, args))
    elif command == "find" and args:
        find(dic_path=dic_path, words=args)
    elif command == "dump" and len(args) == 1:
        dump(dic_path=dic_path, tsv_path=Path(args[0]))
    else:
        print_styled(
            message="Argumentos inválidos\n",
            error_type="ValueError",
            color="red"
        )
        for usage in (
            "python main.py build [carpeta_fuentes]",
            "python main.py find [archivo.dic] <palabra>...",
            "python main.py dump [archivo.dic] <salida.tsv>",
        ):
            print_styled(message=f"📖 Uso: {escape(usage)}", color="cyan")
        print_styled(
            message="📝 Ejemplo: python main.py find vilipendiada \"a carta cabal\"",
            color="cyan"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
