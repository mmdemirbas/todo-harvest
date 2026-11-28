"""Shared test fixtures."""

import json
from pathlib import Path

import pytest

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def jira_fixture():
    with open(FIXTURES_DIR / "jira_issues.json", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture
def notion_db_fixture():
    with open(FIXTURES_DIR / "notion_database.json", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture
def notion_pages_fixture():
    with open(FIXTURES_DIR / "notion_pages.json", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture
def mstodo_lists_fixture():
    with open(FIXTURES_DIR / "mstodo_lists.json", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture
def mstodo_tasks_fixture():
    with open(FIXTURES_DIR / "mstodo_tasks.json", encoding="utf-8") as f:
        return json.load(f)
