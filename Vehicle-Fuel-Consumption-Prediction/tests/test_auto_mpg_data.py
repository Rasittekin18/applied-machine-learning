"""Auto-MPG veri seti bütünlüğü ve ön işleme doğrulama testleri."""

from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "auto-mpg.data"
COLUMNS = [
    "MPG",
    "Cylinders",
    "Displacement",
    "Horsepower",
    "Weight",
    "Acceleration",
    "Model Year",
    "Origin",
]


def test_auto_mpg_dataset_loads_and_imputes_cleanly():
    """auto-mpg.data 398 satır yüklemeli ve '?' eksik Horsepower değerlerini temizlemelidir."""
    assert DATA_PATH.exists(), "auto-mpg.data bulunamadı"
    df = pd.read_csv(
        DATA_PATH,
        names=COLUMNS,
        na_values="?",
        comment="\t",
        sep=" ",
        skipinitialspace=True,
    )
    assert df.shape == (398, 8)
    assert int(df["Horsepower"].isna().sum()) == 6

    df["Horsepower"] = df["Horsepower"].fillna(df["Horsepower"].mean())
    assert int(df.isna().sum().sum()) == 0
    assert df["MPG"].min() > 5.0 and df["MPG"].max() < 60.0
