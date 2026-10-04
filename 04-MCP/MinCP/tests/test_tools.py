import asyncio

import pytest

import tools.docs as docs
import tools.tickets as tickets


@pytest.fixture(autouse=True)
def sample_docs(tmp_path, monkeypatch):
    (tmp_path / "pto.md").write_text("# PTO policy\n\nEmployees get 24 days of paid leave.")
    (tmp_path / "expenses.md").write_text("# Expenses\n\nSubmit within 30 days.")
    monkeypatch.setenv("DOCS_DIR", str(tmp_path))


def test_list_docs():
    assert {d["name"] for d in docs.list_docs()} == {"pto", "expenses"}


def test_search_ranks_relevant_doc_first():
    assert docs.search_docs("paid leave")[0]["name"] == "pto"


def test_search_no_match_returns_empty():
    assert docs.search_docs("zebra") == []


def test_search_needs_a_real_keyword():
    with pytest.raises(ValueError):
        docs.search_docs("a b")


def test_read_doc():
    assert "24 days" in docs.read_doc("pto")


def test_read_doc_blocks_path_traversal():
    with pytest.raises(ValueError):
        docs.read_doc("../secrets")


def test_create_ticket():
    ticket = tickets.create_ticket("Laptop broken", "Screen flickers", "high")
    assert ticket["id"] >= 1 and ticket in tickets.list_tickets()


def test_server_registers_everything():
    from server import mcp

    names = {t.name for t in asyncio.run(mcp.list_tools())}
    assert {"list_docs", "search_docs", "read_doc", "create_ticket", "list_tickets"} <= names
