# Octave-Extra-Content

Octave 包市场的内容层：管包、运行时、工具链的档案事实与供给配方。从哪取、什么 sha、能不能用。不含字节。

核心宿主：[Octave-Full-Wasm](https://github.com/ArchivalEra/Octave-Full-Wasm)（浏览器版 Octave 引擎）
事实系统：[Einfacht](https://github.com/ArchivalEra/Einfacht)

## 为什么有这个仓

浏览器版 Octave 要支持按需装包（优化、统计、符号计算……），但 Octave Forge 有 30 多个包、几百个版本——哪些能在 wasm 里用、从哪取、sha 是什么，需要一个可对账的档案层。

本仓就是那个档案层。宿主从本仓的表读「有什么」，按 sha 从上游拉字节，部署到自己的站点。本仓不运行任何服务，纯静态。

## 一张表（content-list）

```
  包名      版本    sha256      投送形态    内容构成    依赖
  optim    1.6.3   59fb…      pkg        m,src      statistics,struct
  pyodide  314.0.7 …           tree       (能力层)    —
  llvm-wasm 6.0.12 …           tree       (能力层)    —
```

- `form: pkg` = Octave Forge 包；`form: tree` = 运行时能力层（pyodide、llvm-wasm 工具链）
- `content: [m, src]` = 含纯 .m 源码和 C++ 源码（src 包需要 llvm-wasm 才能装载——浏览器内编译）
- `versions[]` = 版本候选集，带 staged/withheld（撤下）状态
- `role` = 消费角色（package / toolchain / language-bridge——toolchain 不走装载，走下载管理）
- `consumer` = 消费面（octave / omc）

表的 schema 与校验器产地是宿主仓 `build/extra-content/`，本仓持有副本（`port/README.md`）。内容语义（四态含义、版本策略、许可台账、`consumer` 车道轴与包含语义、`files[]` 下载闭包键的五条绑定）归本仓。

## 供给配方（recipes/）

每个能力层一份配方：从哪拉字节、用什么 sha 钉版本、部署到站点哪里。

- `recipes/llvm-wasm.md` — 浏览器内 C++ 编译工具链（clang/lld/sysroot，73MB bundle）
- `recipes/pyodide.md` — Python 运行时（SymPy 等给 symbolic 包用）
- `recipes/msl.md` — Modelica 标准库（omc 车道能力层；市场名 `modelica-standard-library`；落位 `assets/msl/`；含挂载语义权威配方）

## 与宿主的分工

| 谁 | 管什么 |
|---|---|
| 本仓 | 包档案事实（`packages/`）、供给配方（`recipes/`）、content-list 语义、端口副本 |
| 宿主 | 引擎、站点、装配（按本仓的表从上游拉字节、部署到同源站点） |
| UI | 消费面（包管理器界面、下载管理） |

上游来源：gnu-octave（Octave Forge）、LLVM-wasm、Pyodide。本仓只存元数据（URL + sha256），不存字节。规则、活状态与复跑命令见 [`AGENTS.md`](AGENTS.md)、[`PRINCIPLES.md`](PRINCIPLES.md) 与 [`STATE.md`](STATE.md)；历史施工与归档文档见 [`HISTORY.md`](HISTORY.md)。

## 目录结构

```
packages/       包档案（每包一个 JSON：版本候选/依赖/许可/upstream 索引）
recipes/        能力层供给配方
port/           content-list 端口规范副本（产地 = 宿主）
tools/          出表工具（forge-shelf.py：--emit 出 content-list / --probe 探 tarball）
                + 发布（make-manifest-v4.py / check-release-v4.py）+ 多源示例（multi-source.mjs）
docs/           保留技术文档（管线经验 / 内存架构 / 发布清单）
zreflect/       Einfacht Trust v2 封签机制层（SEAL.json）
reflect-local/  本仓扩展（hook.py / measure_extra_content.py / check_producer_tools.py / principles.json）
FACTS.json      机器台账（ANCHORS.json 锚定；retractions.json 防回潮；invariants.json 不变量）
questions/      悬案（每个带可证伪的结算判据）
specs/          历史设计规格（WebMCP / Release Contract 演化记录）
PRINCIPLES.md   机器判定原则（AUTO:RULES）
STATE.md        活状态文档（AUTO:FACTS / AUTO:GATES，纯机器渲染）
HISTORY.md      施工史与退役文档归档（非扫描面）
```

## 许可

SPDX-License-Identifier: AGPL-3.0-or-later
