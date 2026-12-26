
import os
import pytest

from place_notes import place_note


def test_creates_new_file(tmp_path):
    path, action = place_note(str(tmp_path), "hello.txt", b"Hello")
    assert action == "created"
    assert os.path.basename(path) == "hello.txt"
    assert open(path, "rb").read() == b"Hello"


def test_reuses_identical_file(tmp_path):
    place_note(str(tmp_path), "hello.txt", b"Hello")
    path, action = place_note(str(tmp_path), "hello.txt", b"Hello")
    assert action == "reused"
    assert os.path.basename(path) == "hello.txt"


def test_renames_different_content(tmp_path):
    place_note(str(tmp_path), "hello.txt", b"First")
    path, action = place_note(str(tmp_path), "hello.txt", b"Second")
    assert action == "renamed"
    assert os.path.basename(path) == "hello (1).txt"


def test_case_insensitive_name_clash(tmp_path):
    place_note(str(tmp_path), "Report.txt", b"First")
    path, action = place_note(str(tmp_path), "report.TXT", b"Second")
    assert action == "renamed"
    assert os.path.basename(path) == "report (1).TXT"


def test_removes_path_separators(tmp_path):
    path, action = place_note(
        str(tmp_path), "maths/homework.txt", b"Maths"
    )
    assert os.path.basename(path) == "mathshomework.txt"
    assert action == "created"


def test_empty_name_becomes_untitled(tmp_path):
    path, action = place_note(str(tmp_path), "", b"Note")
    assert os.path.basename(path) == "Untitled.txt"
    assert action == "created"


def test_removes_control_characters(tmp_path):
    path, action = place_note(
        str(tmp_path), "line\tbreak\nname.txt", b"Note"
    )
    assert os.path.basename(path) == "linebreakname.txt"
    assert action == "created"


def test_handles_multiple_extensions(tmp_path):
    place_note(str(tmp_path), "backup.tar.gz", b"A")
    path, action = place_note(
        str(tmp_path), "backup.tar.gz", b"B"
    )
    assert os.path.basename(path) == "backup.tar (1).gz"
    assert action == "renamed"


def test_hidden_file_has_no_extension(tmp_path):
    place_note(str(tmp_path), ".notes", b"A")
    path, action = place_note(str(tmp_path), ".notes", b"B")
    assert os.path.basename(path) == ".notes (1)"
    assert action == "renamed"


def test_long_name_is_limited_to_100_characters(tmp_path):
    name = "a" * 110 + ".txt"
    path, action = place_note(str(tmp_path), name, b"Long note")
    assert len(os.path.basename(path)) == 100
    assert action == "created"


def test_numbered_file_is_reused(tmp_path):
    place_note(str(tmp_path), "note.txt", b"First")
    place_note(str(tmp_path), "note.txt", b"Second")
    path, action = place_note(str(tmp_path), "note.txt", b"Second")
    assert os.path.basename(path) == "note (1).txt"
    assert action == "reused"
