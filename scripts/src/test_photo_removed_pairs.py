from pathlib import Path

from photo_removed_pairs import unmatched_jpgs


def test_keeps_jpg_with_matching_arw(tmp_path: Path):
    (tmp_path / "DSC00001.ARW").touch()
    (tmp_path / "DSC00001.JPG").touch()
    (tmp_path / "DSC00002.JPG").touch()
    (tmp_path / "DSC00003.ARW").touch()
    (tmp_path / "DSC00003.JPG").touch()

    result = unmatched_jpgs(tmp_path)

    assert [path.name for path in result] == ["DSC00002.JPG"]


def test_ignores_lowercase_extensions(tmp_path: Path):
    (tmp_path / "DSC00001.arw").touch()
    (tmp_path / "DSC00001.jpg").touch()
    (tmp_path / "DSC00002.JPG").touch()

    result = unmatched_jpgs(tmp_path)

    assert [path.name for path in result] == ["DSC00002.JPG"]


def test_ignores_non_jpg_files_and_directories(tmp_path: Path):
    (tmp_path / "DSC00001.JPG").touch()
    (tmp_path / "DSC00001.XML").touch()
    (tmp_path / "notes.txt").touch()
    (tmp_path / "subdir").mkdir()
    (tmp_path / "subdir" / "DSC00002.JPG").touch()

    result = unmatched_jpgs(tmp_path)

    assert [path.name for path in result] == ["DSC00001.JPG"]


def test_empty_directory(tmp_path: Path):
    assert unmatched_jpgs(tmp_path) == []
