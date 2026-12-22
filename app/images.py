import json
from pathlib import Path

import numpy as np

from app.config import IMG_MIN_SIM
from app.llm import embed


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "static" / "images"
METADATA_FILE = BASE_DIR / "data" / "images.json"


def load_images():
    with open(METADATA_FILE, "r") as f:
        return json.load(f)


def retrieve_image(question, answer):
    images = load_images()

    if not images:
        return None

    descriptions = [
        f"search_document: {img['title']}. {img['description']}. "
        f"{' '.join(img['keywords'])}"
        for img in images
    ]

    image_vectors = embed(descriptions)
    query_vector = embed([
        f"search_query: {question} {answer[:500]}"
    ])[0]

    scores = image_vectors @ query_vector
    best_index = int(np.argmax(scores))
    best_score = float(scores[best_index])

    if best_score < IMG_MIN_SIM:
        return None

    best_image = images[best_index]

    return {
        "id": best_image["id"],
        "title": best_image["title"],
        "url": f"/static/images/{best_image['filename']}",
        "score": round(best_score, 3)
    }
