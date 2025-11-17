import contextlib
from pathlib import Path

from typing_custom import StoreNum

if __name__ == "__main__":
  from logging_config import configure_logging

  configure_logging()

from collections.abc import Callable
from datetime import datetime
from decimal import ROUND_FLOOR, Decimal, InvalidOperation
from functools import wraps
from io import BufferedWriter
from logging import getLogger
from os import get_terminal_size
from re import match
from typing import Any

from dateutil.relativedelta import WE, relativedelta
from dateutil.utils import today

from rich.progress import Progress, TaskID

CWD = Path.cwd()


logger = getLogger(__name__)


# Runtime CONSTANTS
DECIMAL_MAX_DIGITS = Decimal("1.00")
TERMINAL_WIDTH = get_terminal_size().columns


def taskgen_whencalled(
  progress: Progress,
  description: str,
  total: int,
  clear_when_finished=False,
  *pbar_args,
  **pbar_kwargs,
):
  def decorator[**P, R, T: Callable[P, R]](func: T) -> Callable[[Any], T]:  # type: ignore
    def starts_task(*altargs, **altkwargs) -> T:
      pbar_kwargs.update(description=description, total=total)
      # If the task is started with different arguments, we override the original ones
      if altargs and pbar_args:
        final_args = (*altargs, *(pbar_args[len(altargs) :]))
      elif altargs:
        final_args = altargs
      else:
        final_args = pbar_args

      if altkwargs:
        pbar_kwargs.update(altkwargs)

      taskid = progress.add_task(*final_args, **pbar_kwargs)

      task = [task for task in progress.tasks if task.id == taskid][0]

      @wraps(func)
      def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        result = func(*args, **kwargs)  # type: ignore
        progress.update(taskid, advance=1)
        if clear_when_finished and task.finished:
          progress.remove_task(taskid)
        return result  # type: ignore

      return wrapper  # type: ignore

    return starts_task

  return decorator


def decimal_converter[T: str](x: T) -> Decimal | T:
  try:
    return Decimal("".join(char for char in x if char.isdigit() or char in [".", "-"]))
  except Exception:
    return x


def truncate_decimal(x: Decimal, exponent: Decimal = DECIMAL_MAX_DIGITS) -> Decimal:
  try:
    return Decimal(x).quantize(exponent, ROUND_FLOOR)
  except (InvalidOperation, TypeError):
    return x


def pbar_writer(pbar: Progress, task_id: TaskID, filestream: BufferedWriter) -> Callable[[bytes], None]:
  def wrapped_writer(data: bytes):
    filestream.write(data)
    pbar.update(task_id, advance=len(data))

  return wrapped_writer


def advance_pbar(pbar: Progress, task_id: TaskID) -> Callable[[bytes], None]:
  def advance(data: bytes):
    pbar.update(task_id, advance=len(data))

  return advance


def get_week_of(week_shift: int = 0) -> datetime:
  """Returns the end date of the week for the current date"""
  now = today() + relativedelta(weeks=week_shift)
  return now + relativedelta(weekday=WE(0))  # Wednesday of target week


class DoNotCacheException[**P](Exception):
  """Exception to indicate that a function's return should not be cached by cached_for_testing"""

  def __init__(self, *args, intended_return: Any = None, **kwargs):
    self.__intended_return = intended_return
    super().__init__(*args)

  @property
  def intended_return(self) -> Any:
    """The intended return value of the function that raised this exception"""
    return self.__intended_return


def convert_storenum_to_str(storenum: StoreNum) -> str:
  return f"SFT{storenum:0>3}"


def convert_str_to_storenum(storenum: str) -> int:
  if matches := match(r"SFT(?P<StoreNum>\d{3})", storenum):
    return int(matches.group("StoreNum"))
  else:
    raise ValueError(f"Invalid Store Number: {storenum}")


def upce_to_upca(upce: str):
  """Test value 04182635 -> 041800000265"""
  if not upce.isdigit():
    return upce
  if len(upce) == 6:
    middle_digits = upce  # assume we're getting just middle 6 digits
  elif len(upce) == 7:
    # truncate last digit, assume it is just check digit
    middle_digits = upce[:6]
  elif len(upce) == 8:
    # truncate first and last digit,
    # assume first digit is number system digit
    # last digit is check digit
    middle_digits = upce[1:7]
  else:
    return upce
  d1, d2, d3, d4, d5, d6 = list(middle_digits)
  if d6 in ["0", "1", "2"]:
    mfrnum = d1 + d2 + d6 + "00"
    itemnum = f"00{d3}{d4}{d5}"
  elif d6 == "3":
    mfrnum = d1 + d2 + d3 + "00"
    itemnum = f"000{d4}{d5}"
  elif d6 == "4":
    mfrnum = d1 + d2 + d3 + d4 + "0"
    itemnum = f"0000{d5}"
  else:
    mfrnum = d1 + d2 + d3 + d4 + d5
    itemnum = f"0000{d6}"
  newmsg = f"0{mfrnum}{itemnum}"
  # calculate check digit, they are the same for both UPCA and UPCE
  check_digit = 0
  odd_pos = True
  for char in str(newmsg)[::-1]:
    check_digit += int(char) * 3 if odd_pos else int(char)
    odd_pos = not odd_pos  # alternate
  check_digit = check_digit % 10
  check_digit = 10 - check_digit
  check_digit = check_digit % 10
  return newmsg + str(check_digit)


def is_not_integer(value: Any) -> bool:
  with contextlib.suppress(TypeError):
    if value % 1 == 0:
      return False
  return True
