if __name__ == "__main__":
  from logging_config import configure_logging

  configure_logging()

from logging import getLogger

logger = getLogger(__name__)

type StoreNum = int
type CustomerID = str | int
type InvoiceNum = str | int


type SheetsValue = int | float | str
type SheetsRangeName = str
type SheetsRangeUpdateValues = list[list[SheetsValue]]
