import shutil

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

SOURCES = {
    "eswikt.jsonl.gz": "https://kaikki.org/eswiktionary/raw-wiktextract-data.jsonl.gz",
    "enwikt-es.jsonl.gz": "https://kaikki.org/dictionary/Spanish/kaikki.org-dictionary-Spanish.jsonl.gz",
    "wn-data-spa.tab": "https://raw.githubusercontent.com/omwn/omw-data/main/wns/mcr/wn-data-spa.tab",
    "es_full.txt": "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/es/es_full.txt",
    "wordnet.zip": "https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/wordnet.zip",
}
TIMEOUT = 60


def fetch(url: str, path: Path) -> None:
    """Descarga un archivo si aún no existe."""
    if path.exists() and path.stat().st_size:
        return

    print(f"descargando {path.name}…")
    # una descarga a medias no debe pasar por fuente completa
    part = path.with_name(path.name + ".part")
    with urlopen(url, timeout=TIMEOUT) as response, part.open("wb") as out:
        shutil.copyfileobj(response, out)
        if response.length:
            raise ConnectionError(f"Descarga incompleta: {url}")
    part.replace(path)


def download_sources(sources_dir: Path) -> None:
    """Descarga las fuentes que falten y descomprime WordNet."""
    sources_dir.mkdir(parents=True, exist_ok=True)
    has_wordnet = (sources_dir / "wordnet").is_dir()

    pending = [name for name in SOURCES if not (name == "wordnet.zip" and has_wordnet)]
    with ThreadPoolExecutor() as pool:
        # list() relanza el error de cualquier descarga
        list(pool.map(lambda name: fetch(url=SOURCES[name], path=sources_dir / name), pending))

    if not has_wordnet:
        with ZipFile(sources_dir / "wordnet.zip") as archive:
            archive.extractall(sources_dir)
