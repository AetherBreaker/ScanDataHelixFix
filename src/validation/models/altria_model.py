if __name__ == "__main__":
  from logging_config import configure_logging

  configure_logging()

from datetime import time
from decimal import Decimal
from logging import getLogger
from typing import Literal, Optional

from typing_custom import StoreNum

from validation import CustomBaseModel

logger = getLogger(__name__)


class AltriaModel(CustomBaseModel):
  """FTX PMUSA Validation Model."""

  AccountNumber: Literal["77412"]
  WeekEndDate: str
  TransactionDate: str
  TransactionTime: time
  TransactionID: int
  StoreNumber: StoreNum
  StoreName: str
  StoreAddress: Optional[str]
  StoreCity: Optional[str]
  StoreState: Optional[str]
  StoreZip: Optional[str]
  Category: str
  ManufacturerName: Optional[str] = None
  SKUCode: str
  UPCCode: str
  ItemDescription: str
  UnitMeasure: str
  QtySold: int
  ConsumerUnits: int
  MultiUnitIndicator: Literal["Y", "N"]
  TotalMultiUnitDiscountQty: Optional[int] = None
  TotalMultiUnitDiscountAmt: Optional[Decimal] = None
  RetailerFundedDiscountName: Optional[str] = None
  RetailerFundedDiscountAmt: Optional[Decimal] = None
  CouponDiscountName: Optional[str] = None
  CouponDiscountAmt: Optional[Decimal] = None
  OtherManufacturerDiscountName: Optional[str] = None
  OtherManufacturerDiscountAmt: Optional[Decimal] = None
  LoyaltyDiscountName: Optional[str] = None
  LoyaltyDiscountAmt: Optional[Decimal] = None
  FinalSalesPrice: Decimal
  StoreTelephone: Optional[int]
  StoreContactName: Optional[str] = None
  StoreContactEmail: Optional[str]
  ProductGroupingCode: Optional[str] = None
  ProductGroupingName: Optional[str] = None
  LoyaltyIDNumber: Optional[str] = None
  AdultTobConsumerPhoneNum: Optional[str] = None
  AgeValidationMethod: Optional[str]
  ManufacturerOfferName: Optional[str] = None
  ManufacturerOfferAmt: Optional[str] = None
  PurchaseType: Optional[str] = None
  ReservedField43: Optional[str] = None
  ReservedField44: Optional[str] = None
  ReservedField45: Optional[str] = None
