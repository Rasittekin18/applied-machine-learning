"""Repository-wide notebook, Python syntax, README, and CSV dataset integrity tests."""

import ast
import json
from pathlib import Path

import pandas as pd


REPO_ROOT = Path(__file__).resolve().parent.parent
IGNORED_TOP_DIRS = {".git", ".github", "tests", "__pycache__", ".pytest_cache"}


def test_all_notebooks_are_valid_json_with_cells():
    """Tüm Jupyter notebook dosyaları geçerli JSON ve en az bir hücre içermelidir."""
    notebooks = [
        p for p in REPO_ROOT.rglob("*.ipynb") if ".ipynb_checkpoints" not in p.parts
    ]
    assert len(notebooks) >= 60

    for nb_path in notebooks:
        data = json.loads(nb_path.read_text(encoding="utf-8"))
        assert isinstance(data.get("cells"), list) and len(data["cells"]) > 0, (
            f"Boş veya bozuk notebook: {nb_path}"
        )
        assert "nbformat" in data, f"nbformat eksik: {nb_path}"


def test_all_python_files_parse_and_project_readmes_exist():
    """Repodaki tüm .py dosyaları sözdizimi hatası vermemeli ve her projede README.md olmalıdır."""
    py_files = [
        p
        for p in REPO_ROOT.rglob("*.py")
        if not any(part in {".venv", "venv", "__pycache__", ".git"} for part in p.parts)
    ]
    assert len(py_files) >= 15
    for py_path in py_files:
        ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))

    project_dirs = [
        d for d in REPO_ROOT.iterdir() if d.is_dir() and d.name not in IGNORED_TOP_DIRS
    ]
    assert len(project_dirs) >= 11
    missing = [
        d.name
        for d in project_dirs
        if not any(p.name == "README.md" for p in d.iterdir())
    ]
    assert not missing, f"README.md eksik proje klasörleri: {missing}"


def test_titanic_cancer_and_jobfit_datasets_integrity():
    """Titanic, Breast Cancer ve JobFit_AI veri setleri beklenen şema ve boyutlara sahip olmalıdır."""
    titanic_train = pd.read_csv(REPO_ROOT / "Titanic_Project" / "train.csv")
    titanic_test = pd.read_csv(REPO_ROOT / "Titanic_Project" / "test.csv")
    assert titanic_train.shape == (891, 12)
    assert titanic_test.shape == (418, 11)
    assert {"PassengerId", "Survived", "Pclass", "Sex", "Age"}.issubset(
        titanic_train.columns
    )

    cancer_df = pd.read_csv(REPO_ROOT / "breast-cancer-classification" / "cancer.csv")
    assert cancer_df.shape == (569, 33)
    assert set(cancer_df["diagnosis"].str.strip().unique()) == {"M", "B"}

    jobfit_df = pd.read_csv(REPO_ROOT / "JobFit_AI" / "data" / "job_postings.csv")
    assert jobfit_df.shape == (720, 5)
    assert list(jobfit_df.columns) == ["Title", "Role", "Level", "Skills", "Description"]

    skills = json.loads(
        (REPO_ROOT / "JobFit_AI" / "data" / "skills_dictionary.json").read_text(
            encoding="utf-8"
        )
    )
    assert len(skills) >= 5
