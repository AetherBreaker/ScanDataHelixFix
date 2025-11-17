if __name__ == "__main__":
  from logging_config import configure_logging

  configure_logging()

from enum import StrEnum, auto
from logging import getLogger
from typing import Any, Self

logger = getLogger(__name__)


class ColNameEnum(StrEnum):
  __exclude__: list[str] = []
  __init_include__: list[str] = []
  __index_items__: list[str] = []

  @classmethod
  def ordered_column_names(cls, *columns: str) -> list[str]:
    columns_list = [str(column) for column in columns]
    return [str(column) for column in cls if str(column) in columns_list]

  @classmethod
  def all_columns(cls) -> list[str]:
    return [str(column) for column in cls if str(column) not in cls.__exclude__ and not str(column).startswith("_")]

  @classmethod
  def err_reporting_columns(cls) -> list[str]:
    """
    Return all columns that are not excluded and do not start with an underscore.
    This is used for error reporting.
    """
    return [
      "err_field_name",
      "err_reason",
      *[str(column) for column in cls if str(column) not in cls.__exclude__ and not str(column).startswith("_")],
    ]

  @classmethod
  def init_columns(cls) -> list[str]:
    if not cls.__init_include__:
      return cls.all_columns()
    return [str(column) for column in cls if str(column) in cls.__init_include__ and not str(column).startswith("_")]

  @classmethod
  def testing_columns(cls) -> list[str]:
    return [str(column) for column in cls if str(column) not in cls.__exclude__]

  @classmethod
  def true_all_columns(cls) -> list[str]:
    return [str(column) for column in cls]

  @classmethod
  def get_enum_index(cls, value: Self) -> int:
    return list(cls).index(value)

  @staticmethod
  def _generate_next_value_(name, start, count, last_values) -> Any:
    """
    Return the member name.
    """
    return name


class AltriaScanHeaders(ColNameEnum):
  AccountNumber = auto()
  WeekEndDate = auto()
  TransactionDate = auto()
  TransactionTime = auto()
  TransactionID = auto()
  StoreNumber = auto()
  StoreName = auto()
  StoreAddress = auto()
  StoreCity = auto()
  StoreState = auto()
  StoreZip = auto()
  Category = auto()
  ManufacturerName = auto()
  SKUCode = auto()
  UPCCode = auto()
  ItemDescription = auto()
  UnitMeasure = auto()
  QtySold = auto()
  ConsumerUnits = auto()
  MultiUnitIndicator = auto()
  TotalMultiUnitDiscountQty = auto()
  TotalMultiUnitDiscountAmt = auto()
  RetailerFundedDiscountName = auto()
  RetailerFundedDiscountAmt = auto()
  CouponDiscountName = auto()
  CouponDiscountAmt = auto()
  OtherManufacturerDiscountName = auto()
  OtherManufacturerDiscountAmt = auto()
  LoyaltyDiscountName = auto()
  LoyaltyDiscountAmt = auto()
  FinalSalesPrice = auto()
  StoreTelephone = auto()
  StoreContactName = auto()
  StoreContactEmail = auto()
  ProductGroupingCode = auto()
  ProductGroupingName = auto()
  LoyaltyIDNumber = auto()
  AdultTobConsumerPhoneNum = auto()
  AgeValidationMethod = auto()
  ManufacturerOfferName = auto()
  ManufacturerOfferAmt = auto()
  PurchaseType = auto()
  ReservedField43 = auto()
  ReservedField44 = auto()
  ReservedField45 = auto()
