"""
Standing checks for the anchor read-depth record (added 2026-12-18, gsw-anchor-read-depth-2026-12-18).

Every external anchor must say how much of its source was read (full_text / partial_text / abstract /
metadata / not_read / not_recorded). A new anchor added without a read-depth row fails here, so migrations
that add anchors must also add one. Rules: docs/audits/ANCHOR_READ_DEPTH_RULES_2026_12_18.md.
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from config import HISTORY_DB  # noqa: E402

pytestmark = pytest.mark.skipif(not Path(HISTORY_DB).exists(), reason="wiki_history.db not present")

DEPTHS = {"full_text", "partial_text", "abstract", "metadata", "not_read", "not_recorded"}
READERS = {"session", "subagent", "owner", "unknown"}


@pytest.fixture(scope="module")
def db():
    con = sqlite3.connect(HISTORY_DB)
    yield con
    con.close()


def test_table_and_view_exist(db):
    names = {n for (n,) in db.execute("SELECT name FROM sqlite_master WHERE type IN ('table','view')")}
    assert {"anchor_read_depth", "anchor_read_depth_latest"} <= names


def test_every_anchor_has_a_read_depth(db):
    missing = [i for (i,) in db.execute(
        "SELECT e.id FROM external_anchors e LEFT JOIN anchor_read_depth_latest l ON l.anchor_id = e.id "
        "WHERE l.id IS NULL")]
    assert missing == [], f"anchors without a read-depth row: {missing[:20]}"


def test_one_latest_row_per_anchor(db):
    dup = db.execute("SELECT anchor_id FROM anchor_read_depth_latest GROUP BY anchor_id HAVING count(*) > 1").fetchall()
    assert dup == []


def test_values_are_valid(db):
    rows = db.execute("SELECT read_depth, reader FROM anchor_read_depth").fetchall()
    assert rows
    assert {d for d, _ in rows} <= DEPTHS
    assert {r for _, r in rows} <= READERS


def test_no_orphan_read_depth_rows(db):
    orphans = db.execute("SELECT count(*) FROM anchor_read_depth r LEFT JOIN external_anchors e "
                         "ON e.id = r.anchor_id WHERE e.id IS NULL").fetchone()[0]
    assert orphans == 0
