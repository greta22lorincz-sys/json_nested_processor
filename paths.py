import re
from typing import Union
from domain import DataError, Err, Ok, Result

Segment = Union[str, int]
TOKEN = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*)|\\[(\\d+)\\]")

def parse_path(path: str) -> Result[list[Segment]]:
    if not isinstance(path, str) or not path:
        return Err(DataError("INVALID_PATH", "Calea trebuie să fie un șir nevid.", str(path)))
    parts, pos, need_key = [], 0, True
    while pos < len(path):
        match = TOKEN.match(path, pos)
        if not match:
            return Err(DataError("INVALID_PATH", f"Format invalid în poziția {pos}.", path))
        key, index = match.groups()
        token = key if key is not None else int(index)
        if need_key and isinstance(token, int):
            return Err(DataError("INVALID_PATH", "Calea trebuie să înceapă cu o cheie.", path))
        if not need_key and isinstance(token, str) and (pos == 0 or path[pos-1] != "."):
            return Err(DataError("INVALID_PATH", "Lipsește separatorul '.'.", path))
        parts.append(token)
        pos = match.end()
        if pos == len(path):
            break
        if path[pos] == ".":
            pos += 1
            need_key = True
            if pos == len(path):
                return Err(DataError("INVALID_PATH", "Calea nu poate termina cu punct.", path))
        elif path[pos] == "[" and isinstance(token, str):
            need_key = False
        else:
            return Err(DataError("INVALID_PATH", f"Caracter neașteptat în poziția {pos}.", path))
    return Ok(parts)
