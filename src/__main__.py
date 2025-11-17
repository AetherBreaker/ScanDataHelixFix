from pathlib import Path

from pandas import DataFrame, read_csv
from rich_custom import LiveCustom
from typing_custom.dataframe_column_names import AltriaScanHeaders
from utils import taskgen_whencalled

CWD = Path.cwd()
INPUT_DIR = CWD / "in"
INPUT_DIR.mkdir(exist_ok=True)
OUTPUT_DIR = CWD / "out"
OUTPUT_DIR.mkdir(exist_ok=True)


ROLL_UPCS: list[str] = (
  read_csv(
    CWD / "Helix UPCs.csv",
    dtype=str,
    header=0,
    names=["Item Name", "UPC"],
    usecols=["UPC"],
  )
  .squeeze()
  .tolist()  # type: ignore
)


with LiveCustom() as live:
  pbar = live.pbar
  for input_file in INPUT_DIR.iterdir():
    df = read_csv(
      input_file,
      sep="|",
      dtype=str,
      header=0,
      names=AltriaScanHeaders.all_columns(),
    )

    invoice_groups = df.groupby(
      by=[AltriaScanHeaders.TransactionID],
      as_index=False,
      group_keys=False,
      dropna=False,
    )[df.columns]

    def apply_fix(group: DataFrame) -> DataFrame:
      return group

    item_lines = invoice_groups.apply(
      taskgen_whencalled(
        progress=pbar,
        description="Applying promotion data to invoices",
        total=len(invoice_groups),
      )(apply_fix)(),  # type: ignore
    )

    output_file = OUTPUT_DIR / input_file.name
    df.to_csv(output_file, index=False)
