"""Repository-wide notebook, README, and CSV dataset integrity tests."""

import json
from pathlib import Path

import pandas as pd


REPO_ROOT = Path(__file__).resolve().parent.parent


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


def test_titanic_and_breast_cancer_datasets_integrity():
    """Titanic ve Breast Cancer CSV veri setleri beklenen boyut ve sütunlara sahip olmalıdır."""
    titanic_train = pd.read_csv(REPO_ROOT / "Titanic_Project" / "train.csv")
    titanic_test = pd.read_csv(REPO_ROOT / "Titanic_Project" / "test.csv")
    assert titanic_train.shape == (891, 12)
    assert titanic_test.shape == (418, 11)
    assert {"PassengerId", "Survived", "Pclass", "Sex", "Age"}.issubset(
        titanic_train.columns
    )
    assert (REPO_ROOT / "Titanic_Project" / "README.md").exists()

    cancer_df = pd.read_csv(REPO_ROOT / "breast-cancer-classification" / "cancer.csv")
    assert cancer_df.shape == (569, 33)
    assert set(cancer_df["diagnosis"].str.strip().unique()) == {"M", "B"}
