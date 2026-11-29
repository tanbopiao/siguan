"""司关核心算子：资产预检。铭文：关口预检，风险不入。"""
from __future__ import annotations
from typing import Any, Callable, Dict, List

Rule = Callable[[Dict[str, Any]], bool]


def precheck(asset: Dict[str, Any], rules: List[Rule]) -> Dict[str, Any]:
    """逐条过规则，全部通过才放行；返回违规明细。"""
    violations = [f"rule_{i+1}" for i, ok in enumerate(r(asset) for r in rules) if not ok]
    return {"pass": not violations, "violations": violations}


def register(rules: List[Rule], extra: List[Rule]) -> List[Rule]:
    """关卡登记：规则只增不覆盖。"""
    return list(rules) + list(extra)

def precheck_default(asset: dict):
    """内置两条预检规则：有归属、体量不过千。"""
    return precheck(asset, [lambda a: a.get("owner") is not None, lambda a: a.get("size", 0) < 1000])

DISPATCH = {"precheck_default": precheck_default}
TOOLS_META = {"precheck_default": {"desc": "司关预检（内置规则：有归属、体量不过千）", "schema": {"type": "object", "properties": {"asset": {"type": "object"}}, "required": ["asset"]}}}
