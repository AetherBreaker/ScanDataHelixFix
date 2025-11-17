from enum import StrEnum
from typing import Any


class CustomStrEnum(StrEnum):
  """
  Custom string enum that returns the member name as the value.
  """

  @staticmethod
  def _generate_next_value_(name, start, count, last_values) -> Any:
    """
    Return the member name.
    """
    return name
