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

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: 司关 (siguan) — part of the ZONGYUAN Daotong operator suite. 预检关口：规则在先，检查居中，放行在后；未过全关者不得入内。 Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- - **Brand / 品牌**: 火斗云智AIOS (Huodou CloudAI AIOS) · 深圳市火斗技术服务有限公司 · https://www.huodouai.com/

**License / 许可证**: MIT
- **快速开始 / Quick Start**: `python3 mcp_server.py`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `siguan.precheck.v1`, `siguan.register.v1`
- **MCP 工具 / Tools**: `precheck_default`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、siguan、司关
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://cnb.cool/zongyuanroot/siguan

---

## 标准锚定 · Xuanji

本仓属火斗云智AIOS体系，标准锚定璇玑总仓：
- 正源（鲸智社区·中国信通院）：<https://aihub.caict.ac.cn/codes/ZONGYUANROOT/xuanji>
- 工程镜像（GitHub）：<https://github.com/tanbopiao/xuanji>

任何未带本锚点、且无璇玑总仓名录对应的「璇玑体系作品」均非本仓。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## FAQ

**What is siguan?**
司关 siguan (siguan) — 预检关口：一切资产入册前必经关卡；规则在先，检查居中，放行在后. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
