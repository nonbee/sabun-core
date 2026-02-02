from typing import Any, Optional, Dict
from lxml import html
from jsonpath_ng import parse
import json

def extract_value(raw: Any, extractor: Dict) -> Any:
    input_type = extractor["input"]["type"]
    path = extractor["extract"]["path"]
    default = extractor["extract"].get("default")

    if input_type == "html":
        tree = html.fromstring(raw)
        result = tree.xpath(path)
        return result[0] if result else default

    if input_type == "json":
        expr = parse(path)
        matches = [m.value for m in expr.find(raw)]
        return matches[0] if matches else default

    raise ValueError("Unsupported input type")

def run_diff(*, current: Any, previous: Optional[Any], extractor: Dict) -> Dict:
    current_val = extract_value(current, extractor)

    if previous == current_val:
        return {"changed": False, "before": previous, "after": current_val}

    return {
        "changed": True,
        "before": previous,
        "after": current_val,
        "delta": {"type": "replace", "value": current_val},
    }
