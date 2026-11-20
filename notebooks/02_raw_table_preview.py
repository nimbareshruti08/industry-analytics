
from pathlib import Path
import pandas as pd

DATA_DIR = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "asi_2023_24"
)

files = sorted(DATA_DIR.glob("*.xls*"))

for file in files:

    print("\n" + "=" * 90)
    print("FILE:", file.name)
    print("=" * 90)

    df = pd.read_excel(
        file,
        header=None,
        engine="xlrd"
    )

    print("Shape:", df.shape)
    print("\nFirst 15 raw rows:\n")

    print(
        df.head(15).to_string(
            index=True,
            header=False
        )
    )
