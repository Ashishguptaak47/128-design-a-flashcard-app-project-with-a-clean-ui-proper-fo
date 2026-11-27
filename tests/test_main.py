import os
import pytest
from main import FlashcardManager

@pytest.fixture
def temp_manager(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    file_path = d / "test_cards.json"
    return FlashcardManager(str(file_path))

def test_initial_cards(temp_manager):
    assert len(temp_manager.cards) > 0

def test_add_card(temp_manager):
    initial_count = len(temp_manager.cards)
    success = temp_manager.add_card("Test Question?", "Test Answer")
    assert success is True
    assert len(temp_manager.cards) == initial_count + 1
    assert temp_manager.cards[-1]["question"] == "Test Question?"
    assert temp_manager.cards[-1]["answer"] == "Test Answer"

def test_add_empty_card(temp_manager):
    initial_count = len(temp_manager.cards)
    success = temp_manager.add_card("   ", "   ")
    assert success is False
    assert len(temp_manager.cards) == initial_count

def test_delete_card(temp_manager):
    temp_manager.add_card("Delete Me", "Answer")
    initial_count = len(temp_manager.cards)
    temp_manager.delete_card(initial_count - 1)
    assert len(temp_manager.cards) == initial_count - 1
