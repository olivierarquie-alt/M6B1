import os
import random

from prefect import flow, task
from prefect.logging import get_run_logger


os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.environ.setdefault("PREFECT_API_URL", "http://127.0.0.1:4200/api")


@task(retries=2, retry_delay_seconds=5)
def check_random():
    logger = get_run_logger()
    value = random.random()

    logger.info(f"Valeur tirée : {value:.3f}")

    if value < 0.5:
        logger.warning("Dérive détectée : retrain nécessaire.")
        raise ValueError("Performance < 0.5, déclenchement du retrain")

    logger.info("OK : pas besoin de retrain.")
    return value


@flow
def periodic_check():
    logger = get_run_logger()
    logger.info("Début du contrôle périodique random-check")

    value = check_random()

    logger.info(f"Contrôle terminé avec succès : {value:.3f}")


if __name__ == "__main__":
    periodic_check.serve(
        name="every-30s",
        interval=30,
    )

    