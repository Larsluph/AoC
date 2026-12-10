import re
from enum import Enum, auto
from typing import Optional, Tuple

class Operation(Enum):
    APPEND = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    OCTAL = auto()
    BACKSPACE = auto()

_APPEND_PATTERN = re.compile(r'\[(\d+)\]')
_MULTIPLY_PATTERN = re.compile(r'\[\*(\d+)\]')
_DIVIDE_PATTERN = re.compile(r'\[/(\d+)\]')
_REPLACE_PATTERN = re.compile(r'\[(\d+)->(\d+)\]')
_OCTAL_PATTERN = re.compile(r'\[oct\]')
_BACKSPACE_PATTERN = re.compile(r'\[bksp\]')

class Microwave:
    _value: int

    def __init__(self):
        self._value = 0

    @property
    def value(self):
        return self._value

    @staticmethod
    def tokenize(instruction: str) -> Tuple[Operation, Optional[int], Optional[int]]:
        if m := _APPEND_PATTERN.match(instruction):
            a, *_ = m.groups()
            return (Operation.APPEND, int(a), None)

        if m := _MULTIPLY_PATTERN.match(instruction):
            a, *_ = m.groups()
            return (Operation.MULTIPLY, int(a), None)

        if m := _DIVIDE_PATTERN.match(instruction):
            a, *_ = m.groups()
            return (Operation.DIVIDE, int(a), None)

        if m := _REPLACE_PATTERN.match(instruction):
            a, b, *_ = m.groups()
            return (Operation.REPLACE, int(a), int(b))

        if _OCTAL_PATTERN.match(instruction):
            return (Operation.OCTAL, None, None)

        if _BACKSPACE_PATTERN.match(instruction):
            return (Operation.BACKSPACE, None, None)

        raise Exception("Unable to tokenize instruction")

    def process_token(self, op: Operation, a: Optional[int] = None, b: Optional[int] = None):
        match op:
            case Operation.APPEND:
                assert a is not None
                self._value *= 10
                self._value += a
            case Operation.MULTIPLY:
                assert a is not None
                self._value *= a
            case Operation.DIVIDE:
                assert a is not None
                self._value //= a
            case Operation.REPLACE:
                assert a is not None
                assert b is not None
                self._value = int(str(self._value).replace(str(a), str(b)))
            case Operation.OCTAL:
                self._value = int(oct(self._value)[2:])
            case Operation.BACKSPACE:
                self._value //= 10
