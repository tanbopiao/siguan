import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from siguan.core import precheck, register


def test_precheck_blocks_risky_asset():
    rules = [lambda a: a.get("owner") is not None, lambda a: a.get("size", 0) < 1000]
    r = precheck({"owner": None, "size": 5000}, rules)
    assert not r["pass"] and r["violations"] == ["rule_1", "rule_2"]


def test_register_only_grows():
    r1 = [lambda a: True]
    r2 = register(r1, [lambda a: True])
    assert len(r2) == 2 and len(r1) == 1
