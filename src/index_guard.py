"""
index_guard.py — make the embedding model a recorded property of the ChromaDB index.

Added 2026-12-19 after an external review found that the query model is chosen
by hardware (config._detect_device) while the stored vectors were built once,
possibly on another machine. A CPU-only machine would embed queries with
bge-base (768-dim) against a bge-large (1024-dim) index.

Three pieces:
  * build_index_metadata()  — what embed_and_store() writes onto the collection
  * check_index()           — what every query path calls before searching;
                              raises IndexMismatchError instead of returning
                              results from the wrong embedding space
  * index_status()          — model, size, build time, and whether the index
                              was built from the current ds_wiki.db
"""
from __future__ import annotations

import hashlib
from pathlib import Path

from config import EMBED_DIM, EMBED_MODEL, SOURCE_DB

REBUILD_HINT = (
    "Rebuild the index on this machine with `python3 -m src.sync`, "
    "or query from a machine whose embedding model matches the index."
)


class IndexMismatchError(RuntimeError):
    """The query embedding model does not match the model that built the index."""


def source_fingerprint(path: Path = SOURCE_DB) -> str:
    """sha256 of ds_wiki.db (file contents, so iCloud/git mtimes do not matter)."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def build_index_metadata(
    chunk_count: int,
    built_at: str,
    snapshot_id: str = "",
    model_name: str = EMBED_MODEL,
    dim: int = EMBED_DIM,
    source_path: Path = SOURCE_DB,
) -> dict:
    """Collection-level metadata recorded at build time (ChromaDB accepts str/int/float/bool)."""
    meta = {
        "embed_model":   model_name,
        "embed_dim":     int(dim),
        "normalized":    True,
        "chunk_count":   int(chunk_count),
        "built_at":      built_at,
        "snapshot_id":   snapshot_id,
        "index_format":  1,
    }
    try:
        meta["source_sha256"] = source_fingerprint(source_path)
    except OSError:
        meta["source_sha256"] = ""
    return meta


def _stored_dim(collection) -> int | None:
    got = collection.get(limit=1, include=["embeddings"])["embeddings"]
    if got is None or len(got) == 0:
        return None
    return len(got[0])


def check_index(collection, model_name: str = EMBED_MODEL, expected_dim: int | None = None) -> dict:
    """
    Refuse to query an index built with a different embedding model.

    * If the index records its model, the names must match.
    * Otherwise (indexes built before 2026-12-19) fall back to comparing the
      stored vector dimension with the query model's dimension.

    Returns a small dict describing the index; raises IndexMismatchError on mismatch.
    """
    if expected_dim is None and model_name == EMBED_MODEL:
        expected_dim = EMBED_DIM
    meta = dict(collection.metadata or {})
    stored_model = meta.get("embed_model")
    stored_dim = meta.get("embed_dim")
    if stored_model and stored_model != model_name:
        raise IndexMismatchError(
            f"Index '{collection.name}' was built with {stored_model}, but this machine "
            f"would embed queries with {model_name}. Similarity scores across two models "
            f"are meaningless. {REBUILD_HINT}"
        )
    if stored_dim is None:
        stored_dim = _stored_dim(collection)
    if expected_dim and stored_dim and int(stored_dim) != int(expected_dim):
        raise IndexMismatchError(
            f"Index '{collection.name}' holds {stored_dim}-dimensional vectors, but "
            f"{model_name} produces {expected_dim}-dimensional queries. {REBUILD_HINT}"
        )
    return {
        "embed_model": stored_model or "unrecorded (index built before 2026-12-19)",
        "embed_dim":   stored_dim,
    }


def index_status(collection, model_name: str = EMBED_MODEL, source_path: Path = SOURCE_DB) -> dict:
    """Model, size, build time, and whether the index matches the current ds_wiki.db."""
    meta = dict(collection.metadata or {})
    try:
        compat = check_index(collection, model_name)
        compatible, problem = True, ""
    except IndexMismatchError as e:
        compat, compatible, problem = {}, False, str(e)
    recorded = meta.get("source_sha256", "")
    if not recorded:
        freshness = "unknown (index does not record which ds_wiki.db it was built from)"
    else:
        try:
            freshness = "current" if recorded == source_fingerprint(source_path) else (
                "stale: ds_wiki.db has changed since the index was built; run `python3 -m src.sync`"
            )
        except OSError:
            freshness = "unknown (ds_wiki.db not readable)"
    return {
        "collection":       collection.name,
        "vector_count":     collection.count(),
        "index_model":      meta.get("embed_model", compat.get("embed_model", "unrecorded")),
        "index_dim":        meta.get("embed_dim", compat.get("embed_dim")),
        "query_model":      model_name,
        "compatible":       compatible,
        "problem":          problem,
        "built_at":         meta.get("built_at", "unrecorded"),
        "snapshot_id":      meta.get("snapshot_id", "unrecorded"),
        "source_freshness": freshness,
    }
