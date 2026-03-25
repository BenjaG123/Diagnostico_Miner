import logging
import os
import subprocess
import tempfile

from extractor import extract_python_words, extract_java_words

log = logging.getLogger(__name__)


BATCH_SIZE = 50


def process_repo(clone_url: str, language: str, on_batch=None) -> list[str]:
    all_words = []
    with tempfile.TemporaryDirectory() as tmp_dir:
        log.info(f"Clonando {clone_url} ...")
        try:
            subprocess.run(
                ["git", "clone", "--depth", "1", "--single-branch", "--quiet", clone_url, tmp_dir],
                check=True,
                timeout=120,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
            log.warning(f"Fallo al clonar {clone_url}: {e}")
            return []

        extension = ".py" if language == "python" else ".java"
        extractor = extract_python_words if language == "python" else extract_java_words

        batch = []
        for root, dirs, files in os.walk(tmp_dir):
            visible = [d for d in dirs if not d.startswith(".")]
            dirs.clear()
            dirs.extend(visible)
            for fname in files:
                if fname.endswith(extension):
                    words = extractor(os.path.join(root, fname))
                    all_words.extend(words)
                    batch.extend(words)
                    if on_batch and len(batch) >= BATCH_SIZE:
                        on_batch(batch)
                        batch = []
        if on_batch and batch:
            on_batch(batch)

    log.info(f"Se extrajeron {len(all_words)} palabras de {clone_url}")
    return all_words
