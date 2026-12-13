from typing import Any, Callable, Iterable, Union
from domain import DataError, Err, Ok, Result
from paths import Segment, parse_path

def get_path(document: Any, path: str) -> Result[Any]:
    parsed = parse_path(path)
    if isinstance(parsed, Err): return parsed
    current = document
    for part in parsed.value:
        if isinstance(part, str):
            if not isinstance(current, dict):
                return Err(DataError("WRONG_TYPE", f"Se aștepta obiect, s-a primit {type(current).__name__}.", path))
            if part not in current:
                return Err(DataError("MISSING_FIELD", f"Nu există câmpul '{part}'.", path))
            current = current[part]
        else:
            if not isinstance(current, list):
                return Err(DataError("WRONG_TYPE", f"Se aștepta listă, s-a primit {type(current).__name__}.", path))
            if part >= len(current):
                return Err(DataError("MISSING_INDEX", f"Nu există indexul {part}.", path))
            current = current[part]
    return Ok(current)

def _set(current: Any, parts: list[Segment], value: Any, path: str) -> Result[Any]:
    head, *tail = parts
    if isinstance(head, str):
        if not isinstance(current, dict):
            return Err(DataError("WRONG_TYPE", "Se aștepta un obiect.", path))
        if head not in current:
            return Err(DataError("MISSING_FIELD", f"Nu există câmpul '{head}'.", path))
        old = current[head]
        if tail:
            result = _set(old, tail, value, path)
            if isinstance(result, Err): return result
            new = result.value
        else:
            new = value
        if new is old or (not tail and type(old) is type(new) and old == new):
            return Ok(current)
        copied = current.copy()
        copied[head] = new
        return Ok(copied)
    if not isinstance(current, list):
        return Err(DataError("WRONG_TYPE", "Se aștepta o listă.", path))
    if head >= len(current):
        return Err(DataError("MISSING_INDEX", f"Nu există indexul {head}.", path))
    old = current[head]
    if tail:
        result = _set(old, tail, value, path)
        if isinstance(result, Err): return result
        new = result.value
    else:
        new = value
    if new is old or (not tail and type(old) is type(new) and old == new):
        return Ok(current)
    copied = current.copy()
    copied[head] = new
    return Ok(copied)

def set_path(document: Any, path: str, value: Any) -> Result[Any]:
    parsed = parse_path(path)
    if isinstance(parsed, Err): return parsed
    return _set(document, parsed.value, value, path)

def update_path(document: Any, path: str, function: Callable[[Any], Any]) -> Result[Any]:
    old = get_path(document, path)
    if isinstance(old, Err): return old
    try:
        return set_path(document, path, function(old.value))
    except Exception as exc:
        return Err(DataError("TRANSFORM_ERROR", str(exc), path))

def extract(document: Any, paths: Iterable[str]) -> Result[dict[str, Any]]:
    result = {}
    for path in paths:
        value = get_path(document, path)
        if isinstance(value, Err): return value
        result[path] = value.value
    return Ok(result)

def sum_values(documents: Iterable[Any], path: str) -> Result[Union[int, float]]:
    total = 0
    for i, doc in enumerate(documents):
        value = get_path(doc, path)
        if isinstance(value, Err):
            return Err(DataError(value.error.code, f"Documentul {i}: {value.error.message}", path))
        if isinstance(value.value, bool) or not isinstance(value.value, (int, float)):
            return Err(DataError("WRONG_TYPE", f"Documentul {i}: valoarea nu este numerică.", path))
        total += value.value
    return Ok(total)

def group_sum(documents: Iterable[Any], group_path: str, value_path: str) -> Result[dict[Any, Union[int, float]]]:
    totals = {}
    for i, doc in enumerate(documents):
        group, value = get_path(doc, group_path), get_path(doc, value_path)
        if isinstance(group, Err): return group
        if isinstance(value, Err): return value
        if isinstance(value.value, bool) or not isinstance(value.value, (int, float)):
            return Err(DataError("WRONG_TYPE", f"Documentul {i}: valoarea nu este numerică.", value_path))
        try: totals[group.value] = totals.get(group.value, 0) + value.value
        except TypeError: return Err(DataError("WRONG_TYPE", "Cheia de grup nu este validă.", group_path))
    return Ok(totals)
