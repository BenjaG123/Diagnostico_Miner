import csv
import os
import time
import logging

from cloner import process_repo
from storage import load_word_counts, save_word_counts

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [MINER] %(levelname)s %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)

DATA_DIR = os.environ.get("DATA_DIR", "/app/data")
REPOS_CSV = os.path.join(DATA_DIR, "repos.csv")
SLEEP_BETWEEN_REPOS = 2
SLEEP_BETWEEN_CYCLES = 60


def load_repos() -> list[dict]:
    repos = []
    if not os.path.exists(REPOS_CSV):
        log.error(f"Archivo de repositorios no encontrado: {REPOS_CSV}")
        return []
    with open(REPOS_CSV, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row.get("url") and row.get("lenguaje"):
                repos.append(row)
    return repos


def save_batch(batch: list[str], word_counts: dict) -> None:
    for w in batch:
        word_counts[w] = word_counts.get(w, 0) + 1
    save_word_counts(word_counts)
    log.info(f"Guardado parcial. Total de palabras unicas: {len(word_counts)}")


def main():
    log.info("Iniciando el miner...")

    repos = load_repos()
    log.info(f"Se cargaron {len(repos)} repositorios desde {REPOS_CSV}")

    word_counts = load_word_counts()
    log.info(f"Se cargaron {len(word_counts)} palabras existentes desde almacenamiento")

    processed: set[str] = set()
    cycle = 0

    while True:
        cycle += 1
        log.info(f"=== Ciclo {cycle} ===")

        for repo in repos:
            name = repo["nombre"]
            url = repo["url"]
            language = repo["lenguaje"].strip().lower()

            if url in processed:
                log.info(f"[{language.upper()}] Saltando {name} (ya procesado)")
                continue

            log.info(f"[{language.upper()}] Procesando {name}")
            process_repo(url, language, on_batch=lambda batch: save_batch(batch, word_counts))
            processed.add(url)
            log.info(f"Listo con {name}")

            time.sleep(SLEEP_BETWEEN_REPOS)

        log.info(f"Ciclo {cycle} completado. Esperando {SLEEP_BETWEEN_CYCLES}s antes del siguiente ciclo...")
        time.sleep(SLEEP_BETWEEN_CYCLES)


if __name__ == "__main__":
    main()