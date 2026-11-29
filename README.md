# 司关 · siguan

> 铭文：关口预检，风险不入

## 逻辑本体

预检关口：一切资产入册前必经关卡；规则在先，检查居中，放行在后——未过全关者不得入内。

## 架构

```
src/siguan/
├── core.py    # precheck 预检算子
├── cli.py
└── ...
tests/test_core.py
```

## 算子注册

- `siguan.precheck.v1`
- `siguan.register.v1`

## 用法

```
python -c "from siguan.core import precheck; precheck(asset, rules)"
```
