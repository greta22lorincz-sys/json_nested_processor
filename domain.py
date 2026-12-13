from dataclasses import dataclass
from typing import Any, Generic, TypeVar, Union

T = TypeVar("T")

@dataclass(frozen=True)
class DataError:
    code: str
    message: str
    path: str = ""

    def __str__(self):
        return f"{self.code}{' la ' + self.path if self.path else ''}: {self.message}"

@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T

@dataclass(frozen=True)
class Err:
    error: DataError

Result = Union[Ok[T], Err]
