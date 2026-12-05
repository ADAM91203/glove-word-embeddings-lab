"""Shared support for the four CPU NLP labs. Run the notebooks; edits here are not needed."""
from pathlib import Path
import re
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
RESULTS = BASE_DIR / "results"
RESULTS.mkdir(exist_ok=True)

def tokens(text):
    """Lowercase English tokens; keep apostrophes and negation words."""
    return re.findall(r"[a-z]+(?:'[a-z]+)?", str(text).lower())

def find_glove():
    candidates = [BASE_DIR / "data" / "glove.6B.50d.txt", BASE_DIR / "glove.6B.50d.txt"]
    candidates += [parent / "glove.6B.50d.txt" for parent in list(BASE_DIR.parents)[:3]]
    for file in candidates:
        if file.is_file():
            return file
    raise FileNotFoundError(
        "Download glove.6B.50d.txt using the link in README.md and place it in data/. "
        "Download the actual text file, not the web page, then run this cell again.")

def load_glove(max_words=50000, extra_words=()):
    """Read the first max_words vectors and requested extra words. No network calls.
    max_words=0 loads only extra_words. Returns {word: float32 vector of length 50}.
    """
    if max_words < 0:
        raise ValueError("max_words must be non-negative.")
    wanted = set(extra_words)
    vectors = {}
    file = find_glove()
    with file.open(encoding="utf-8") as stream:
        for i, line in enumerate(stream):
            word, _, rest = line.rstrip().partition(" ")
            if i < max_words or word in wanted:
                vector = np.fromstring(rest, sep=" ", dtype=np.float32)
                if vector.shape != (50,) or not np.isfinite(vector).all():
                    raise ValueError("Invalid GloVe line. Check that the file is the real 50d text file.")
                vectors[word] = vector
                wanted.discard(word)
            if i + 1 >= max_words and not wanted:
                break
    if not vectors:
        raise ValueError("No vectors loaded. Check the file and requested words.")
    print(f"Loaded {len(vectors):,} word vectors (50 dimensions).")
    return vectors

def cosine(a, b):
    a, b = np.asarray(a), np.asarray(b)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / denominator) if denominator else 0.0

def mean_vector(text, vectors):
    known = [vectors[word] for word in tokens(text) if word in vectors]
    return np.mean(known, axis=0).astype(np.float32) if known else np.zeros(50, dtype=np.float32)

def save_table(df, filename):
    file = RESULTS / filename
    df.to_csv(file, index=False, encoding="utf-8-sig")
    print("Saved:", file.name)
    return file

def save_figure(fig, filename):
    file = RESULTS / filename
    fig.savefig(file, dpi=150, bbox_inches="tight", facecolor="white")
    print("Saved:", file.name)
    return file
