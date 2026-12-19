"""
Platform guards added 2026-12-19 after an external (ChatGPT) review of the repo:

1. similarity tiers are worded as retrieval proximity, not scientific confidence;
2. add_link / add_links_batch validate endpoints, types, descriptions and
   duplicates, and default to a dry run;
3. MCP server instructions read counts live from ds_wiki.db;
4. the ChromaDB index records its embedding model, and queries refuse a mismatch;
5. index rebuilds are staged, so a failed rebuild leaves the last good index.
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

import numpy as np
import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import chromadb  # noqa: E402

from config import CHROMA_COLLECTION, CHROMA_DIR, EMBED_DIM, EMBED_MODEL, SOURCE_DB, score_to_tier, TIER_MEANING  # noqa: E402
from index_guard import IndexMismatchError, build_index_metadata, check_index, index_status  # noqa: E402

HAVE_DB = Path(SOURCE_DB).exists()


# ── 1. tier wording ──────────────────────────────────────────────────────────

def test_tier_thresholds_unchanged():
    assert score_to_tier(0.95) == "1"
    assert score_to_tier(0.90) == "1"
    assert score_to_tier(0.87) == "1.5"
    assert score_to_tier(0.83) == "2"
    assert score_to_tier(0.50) == "2"


def test_tiers_not_described_as_confidence():
    assert "not scientific confidence" in TIER_MEANING
    for f in ("config.py", "mcp_server.py"):
        text = (SRC / f).read_text()
        assert "definitionally certain" not in text, f
        assert "objective confidence" not in text, f
    assert "BGE-Small" not in (SRC / "mcp_server.py").read_text()


# ── 4. model/index guard ─────────────────────────────────────────────────────

def _col(tmp_path, name="coll", meta=None, dim=4, n=3):
    client = chromadb.PersistentClient(path=str(tmp_path / "chroma"))
    col = client.create_collection(name, metadata={"hnsw:space": "cosine", **(meta or {})})
    rng = np.random.default_rng(0)
    col.add(ids=[f"i{k}" for k in range(n)], embeddings=rng.normal(size=(n, dim)).tolist(),
            documents=[f"d{k}" for k in range(n)])
    return client, col


def test_check_index_refuses_other_model(tmp_path):
    _, col = _col(tmp_path, meta={"embed_model": "some/other-model", "embed_dim": 4})
    with pytest.raises(IndexMismatchError, match="built with some/other-model"):
        check_index(col, "BAAI/bge-base-en-v1.5", expected_dim=4)


def test_check_index_refuses_wrong_dimension_without_metadata(tmp_path):
    _, col = _col(tmp_path, dim=1024)
    with pytest.raises(IndexMismatchError, match="1024-dimensional"):
        check_index(col, "BAAI/bge-base-en-v1.5", expected_dim=768)


def test_check_index_accepts_match(tmp_path):
    _, col = _col(tmp_path, meta={"embed_model": "m", "embed_dim": 4})
    assert check_index(col, "m", expected_dim=4)["embed_dim"] == 4


# ── 5. staged rebuild ────────────────────────────────────────────────────────

def _replace(client, name, ids, emb, meta_dim):
    from embedder import replace_collection
    return replace_collection(
        client, name, ids, emb, [f"doc {i}" for i in ids], [{"k": i} for i in ids],
        collection_metadata={"embed_model": "m", "embed_dim": meta_dim, "chunk_count": len(ids)},
    )


def _names(client):
    return sorted(getattr(c, "name", c) for c in client.list_collections())


def test_replace_collection_swaps_and_records_model(tmp_path):
    client = chromadb.PersistentClient(path=str(tmp_path / "chroma"))
    rng = np.random.default_rng(1)
    _replace(client, "main", ["a", "b", "c"], rng.normal(size=(3, 4)), 4)
    col = _replace(client, "main", ["x", "y"], rng.normal(size=(2, 4)), 4)
    assert col.count() == 2 and col.metadata["embed_model"] == "m"
    assert _names(client) == ["main"]          # no staging / previous left behind


@pytest.mark.parametrize("ids,emb,dim", [
    ([], np.zeros((0, 4)), 4),                          # empty
    (["p", "q"], np.zeros((2, 5)), 4),                  # wrong dimension
    (["p", "q"], np.array([[np.nan] * 4, [0.0] * 4]), 4),  # non-finite
    (["p", "p"], np.ones((2, 4)), 4),                   # duplicate ids
])
def test_failed_rebuild_keeps_old_index(tmp_path, ids, emb, dim):
    client = chromadb.PersistentClient(path=str(tmp_path / "chroma"))
    _replace(client, "main", ["a", "b", "c"], np.random.default_rng(2).normal(size=(3, 4)), 4)
    with pytest.raises(ValueError):
        _replace(client, "main", ids, emb, dim)
    assert client.get_collection("main").count() == 3
    assert _names(client) == ["main"]


def test_index_metadata_records_source_fingerprint(tmp_path):
    db = tmp_path / "x.db"; db.write_bytes(b"abc")
    meta = build_index_metadata(chunk_count=3, built_at="t", source_path=db)
    assert meta["embed_model"] == EMBED_MODEL and meta["embed_dim"] == EMBED_DIM
    assert len(meta["source_sha256"]) == 64


def test_index_status_detects_stale_source(tmp_path):
    db = tmp_path / "x.db"; db.write_bytes(b"v1")
    meta = build_index_metadata(chunk_count=3, built_at="t", source_path=db, model_name="m", dim=4)
    _, col = _col(tmp_path, meta=meta)
    assert index_status(col, "m", source_path=db)["source_freshness"] == "current"
    db.write_bytes(b"v2")
    assert index_status(col, "m", source_path=db)["source_freshness"].startswith("stale")


@pytest.mark.skipif(not (Path(CHROMA_DIR).exists() and HAVE_DB), reason="index not present")
def test_live_index_compatible_with_this_machine():
    col = chromadb.PersistentClient(path=str(CHROMA_DIR)).get_collection(CHROMA_COLLECTION)
    check_index(col, EMBED_MODEL)


# ── 2 & 3. MCP server: link validation, dry run, live instructions ───────────

@pytest.fixture(scope="module")
def mcp():
    if not HAVE_DB:
        pytest.skip("ds_wiki.db not present")
    import mcp_server
    return mcp_server


@pytest.fixture()
def ro(mcp):
    conn = sqlite3.connect(f"file:{SOURCE_DB}?mode=ro", uri=True)
    yield conn
    conn.close()


def _unlinked_pair(conn):
    ids = [r[0] for r in conn.execute("SELECT id FROM entries ORDER BY id LIMIT 60")]
    linked = {(a, b) for a, b in conn.execute("SELECT source_id, target_id FROM links")}
    for a in ids:
        for b in ids:
            if a != b and (a, b) not in linked:
                return a, b
    pytest.skip("no unlinked pair found")


GOOD_DESC = "Both use the same scaling exponent derived from the same conservation law."


def test_link_types_come_from_table(mcp, ro):
    types = mcp._valid_link_types(ro)
    assert {"loosely parallels", "disambiguates from", "analogous to"} <= types


def test_valid_link_passes(mcp, ro):
    a, b = _unlinked_pair(ro)
    row, reason = mcp._validate_link(ro, dict(source_id=a, target_id=b, link_type="tests",
                                              description=GOOD_DESC, similarity_score=0.86),
                                     mcp._valid_link_types(ro))
    assert reason == "" and row["confidence_tier"] == "1.5"


@pytest.mark.parametrize("change,needle", [
    (dict(source_id="NOPE999"), "Unknown source"),
    (dict(target_id="NOPE999"), "Unknown target"),
    (dict(link_type="is vaguely like"), "Invalid link_type"),
    (dict(description="similar"), "basis"),
])
def test_invalid_links_rejected(mcp, ro, change, needle):
    a, b = _unlinked_pair(ro)
    lnk = dict(source_id=a, target_id=b, link_type="tests", description=GOOD_DESC)
    lnk.update(change)
    row, reason = mcp._validate_link(ro, lnk, mcp._valid_link_types(ro))
    assert row is None and needle in reason


def test_self_and_duplicate_links_rejected(mcp, ro):
    types = mcp._valid_link_types(ro)
    a, _ = _unlinked_pair(ro)
    assert mcp._validate_link(ro, dict(source_id=a, target_id=a, link_type="tests",
                                       description=GOOD_DESC), types)[0] is None
    s, t, lt = ro.execute("SELECT source_id, target_id, link_type FROM links "
                          "WHERE source_id IN (SELECT id FROM entries) "
                          "AND target_id IN (SELECT id FROM entries) LIMIT 1").fetchone()
    row, reason = mcp._validate_link(ro, dict(source_id=s, target_id=t, link_type=lt,
                                              description=GOOD_DESC), types)
    assert row is None and "already exists" in reason


def test_gate_conjecture_and_external_endpoints(mcp, ro):
    gate = ro.execute("SELECT id FROM gates LIMIT 1").fetchone()[0]
    conj = ro.execute("SELECT id FROM conjectures LIMIT 1").fetchone()[0]
    assert mcp._endpoint_exists(ro, gate)
    assert mcp._endpoint_exists(ro, conj)
    assert mcp._endpoint_exists(ro, f"conj_{conj}")
    assert not mcp._endpoint_exists(ro, "Foo (external)")
    assert mcp._endpoint_exists(ro, "Foo (external)", allow_external=True)


def test_add_link_defaults_to_dry_run_and_writes_nothing(mcp, ro):
    a, b = _unlinked_pair(ro)
    before = ro.execute("SELECT COUNT(*) FROM links").fetchone()[0]
    fn = getattr(mcp.add_link, "fn", mcp.add_link)
    out = fn(source_id=a, target_id=b, link_type="tests", description=GOOD_DESC)
    assert out["success"] and out["dry_run"] and out["proposed_row"]["source_id"] == a
    batch = getattr(mcp.add_links_batch, "fn", mcp.add_links_batch)
    out2 = batch(links=[dict(source_id=a, target_id=b, link_type="tests", description=GOOD_DESC),
                        dict(source_id=a, target_id=b, link_type="tests", description=GOOD_DESC)])
    assert out2["dry_run"] and out2["valid_count"] == 1 and len(out2["failed"]) == 1
    assert ro.execute("SELECT COUNT(*) FROM links").fetchone()[0] == before


def test_instructions_read_live_counts(mcp, ro):
    text = mcp._build_instructions()
    n = ro.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
    assert f"{n} entries" in text
    assert "199 entries" not in text and "1562" not in text
    assert "not evidence" in text
