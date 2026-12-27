# HISTORY.md · 施工史与非公示归档（Einfacht 不扫，不作事实遵守）

> **纯历史记录。** 记录「当时为什么这么改」与已退役文档原文，不代表此刻状态。
> 此刻状态看 [`STATE.md`](STATE.md)（机器渲染台账与闸门）与 [`PRINCIPLES.md`](PRINCIPLES.md)（机器判定原则）；
> 未决事项看 [`questions/`](questions/)；已推翻断言看 [`retractions.json`](retractions.json)。
> **三条规矩**：1. Einfacht 不扫本文件；2. 本文件内容不作当前事实；3. append-only。

---

## 〇、2026-12-27 · 仓库清空归档：转向原生 GNU Octave `pkg` 投喂工具链

- **触发原因**：上游 `Octave-Full-Wasm`（`7da14ee` / `9e35e3e`）已移除旧市场层（`assets/forge-catalog.json`、`assets/m/forge.js`、`assets/m/pkgfix.js`、`assets/data/installed_packages.m`、`build/extra-content/*`、`assets/octdir*`）及浏览器内 LLVM 编译管线（`de839f5`），改用原生 GNU Octave `pkg`（`OctaveAssets.installPackage(input, opts)` + `<pkg>-<ver>-{wasm32,wasm64}-api-v61.tar.gz` 预编译二进制包，零 `src/`、零 symlink、`PKG_ADD autoload()`、`dylink.0` 架构强校验）。
- **仓库新定位**：不再维护旧市场档案与 `content-list` 协议，清空后从零设计**原生 `pkg` 投喂工具链**。
- **归档边界**：旧全量文件保留在 Git 历史（清空前最后提交 `615567c`，不含未提交的 `suite_seq=46` 中间态升级），可随时用 `git show 615567c:<路径>` 查阅或取回（例如旧 `LICENSE`、`tools/make-manifest-v4.py`、`recipes/pyodide.md`、`recipes/msl.md` 等）。
- **清空前 Einfacht 升级记录**：当日已将旧仓成功升至 `Einfacht` `ef7b4c6`（`suite_seq=46`，OIDC `attest-suite` 通过）并完成 `#2`–`#10` 审批；因决定全仓清空重来，该升级随旧文件一并移除，待新骨架就绪后按 `suite_seq=46` 干净初始化。

---

## 一、2026-11-24 · Einfacht Trust v2 升级、文档收拢与 `mail/` 系统退役

- 机制层从 `b815cd1`/`351dc7b` 升级至 Trust v2（`zreflect/SEAL.json` + `ANCHORS.json` + `knobs.json` + `reflect-local/`）。
- 退役 `reflect-hooks/`、`gates-selftest.sh`、`build/facts.py`、`REFLECT_NAKED_MIN=99999999` 与 `REFLECT_NO_PRINCIPLES=1`，启用 `PRINCIPLES.md` 与 `reflect-local/hook.py --chain`。
- 退役 `mail/` 邮箱与 `tools/mail-read.py`，跨仓协作改用 T3 Code 跨线程通信。
- 将旧 `STATE.md` 叙事与三份已退役过程文档（`docs/FACT-SYSTEM.md`、`docs/README-internal.md`、`docs/SNAPSHOT-2026-10-31.md`）收拢至本文件。

---

## 二、原 `STATE.md` 叙事归档（2026-10-14 ～ 2026-11-12）

## 本仓在管线里的角色

**生产适配器 + Forge 包与能力层的产地**：出**档案事实**（`packages/`）、**供给配方**
（`recipes/`）、**端口规范副本**（`port/`）、**事实系统运维**（`zreflect/` + `build/` +
`questions/`），并接**「内容契约」面向 UI 的那条边**（治理面：字段 / 四态语义 / 版本策略 /
许可台账）。**自 2026-11-01 起，13 个 Forge 包与能力层资产由本仓发 GitHub Release**
（用户裁定：「**你为产地吧，你维护的就是市场标准与所有可以直接拿来用的 forge 包**」）。
**仍不含字节进 git、不装配站点、不运行服务**——字节在 release（发布面），不在仓库内容。
字节同源由宿主 `Octave-Full-Wasm` 装配（COEP 下同源是硬约束）。完整分工见 `docs/FORK-PIPELINE.md`。

### ★★ 两种协议**完全不相干**（2026-11-02 用户裁定）

**用户原话：「我说的解耦，是两种协议完全不相干，一种管分发，一种管市场聚合。」**

| | **分发协议**（release 契约） | **市场协议**（内容契约 / content-list） |
|---|---|---|
| 管什么 | **怎么把一份字节发出去、取得回来** | **市场里有什么、能不能用、给谁用** |
| 权威 | `Static-Contract`（我退为上游需求方） | **本仓**（内容语义）+ 宿主 schema |
| 数据形态 | `manifest.json` + 分片 asset，`catalogue.json` 指路 | `entries[]`：`name/version/deps/content/consumer/role/form/...` |
| 身份粒度 | **发布物**（`manifest_sha256`）与**载荷**（`entry.sha256`） | **包**（`sha256`/`size`，包自己的身份） |
| 取址 | `base`（release 直链）＋ manifest 里的裸文件名 | `url`（**站内同源相对路径**）＋站点 base |
| 变更驱动 | 有新 tag | 有新版包 / 语义变更 |

**⇒ 两者唯一的"联系"是「同一批字节被两份契约分别记录了自己的身份」——
那不是耦合，那是各自诚实。** 实测：`cgi` 的载荷 sha 在两侧都是 `4187eb2a…`，
因为它**是包自己的身份**，不是某个协议的外键。

- **★ `acquisition.releaseRef` 永不实施（原计划已删）**：曾经的"第 6 步：内容契约加
  `acquisition` 引用 release"是**错误方向**——那会让市场契约依赖分发契约的标识符，
  一旦换分发方（GitHub → CF → 对象存储）市场表就得跟着改。
  **实测支撑**：宿主 `build/extra-content/content-list.schema.json` 里**从来没有**这个字段
  （`grep acquisition` ⇒ 空），`forge-catalog.json` 的 17 条**没有一条** `url` 指向 release。
  ⇒ **解耦在实现层早已成立，只是计划文本里挂着一个不该做的待办。已删。**
- **判据（往后怎么守）**：**市场表里的任何字段都不许取自分发侧的唯一标识**
  （`tag` / `base` / `manifest_sha256`）。市场表要取址，就用**自己语义下的 `url`**（站内同源），
  分发侧怎么发是它自己的事。**反过来，分发契约也不许引用 `name/version/deps/consumer`。**

- **★ `product` 不许当车道身份（2026-11-10，UI `156` 报告 + 用户当场否掉）**：UI 设计
  「CI 车道供给切到 release/产品树」时曾提以 release manifest 的 `product` 当车道身份，
  **与 `acquisition.releaseRef` 同族**（让消费侧身份依赖分发方标识）。**实测**：host
  `octave-full-wasm-v0.1.0/manifest.json`（schema 3）`products` 三键
  `wasm32 / wasm64std / wasm64ip`，entries 全是 `octave.{data,js,wasm} × 三产品`
  ⇒ `product` 是「release 内第几组字节」的**投送坐标**。**逐题答（回信 UI `020`）**：
  A1 车道身份声明地 = **引擎契约**（宿主 ↔ UI，三车道选档；本仓不碰、不指定内容契约
  既有字段兼任，不新增字段）；A2 `wasm64 ↔ w64` **不是两仓值域分叉**——宿主
  `validate-content-list.py` 对 `kind:'engine'` 按 kind 扩词表（`…/base/w64/omc`），
  注释明写「arch = lane 值，索引键不是版本轴」；站点表 `llvm-wasm:w64`、`omc:omc`
  是 lane 索引键，与分发侧 `arch:wasm64`（投送描述）同名两义，**无需归一**。
  **转呈宿主 `071`（请按引擎契约面给声明）/ 知会 SC `075`（协议不动）**。
  ⚠️ 投递坑复现：Write 落 `/mnt/hdd/antigravity-projects/Octave-UI/` 被解析到
  zcode 侧工作树（宿主 `mail/015` B2 同款），已复制回 antigravity 真实活动树并逐字核对。
- **★ 声明已到 + 同源性实测（2026-11-10 wo-u 回访 UI，STATE 落账）**：宿主 v0.1.1
  manifest（11-10 发布）新增 **`lanes` 键**（`wasm32-final/master/IllegalPerformance`
  → `product` 映射 + `arch/threads/coi_required`；v0.1.0 无此键）——引擎契约的
  车道声明已正式存在。UI 已拆 `LANE_PRODUCT` 改读该投影（其 commit `f559bfc`，
  对拍锚锁行为逐字一致 + 手写表回潮即红）。**同源性实测**（走 assets API 取
  manifest 对 sha）：`site/w64/` 三件与 release `wasm64ip` 逐字同源
  （wasm `78dea75c…` / js `31d9ec02…` / data `0ee2fca1…`）；
  **不同构的只有 base 档**（site wasm `1ed3e528…`，9-25 构建，vs release `wasm32`
  `a4f5a414…`）⇒ UI 的 CI 供给切换 = 换 base 档引擎字节 = 换引擎版本，
  **属产品决策，球在宿主**（UI `questions/07`；已 wo-u 通知宿主）。
- **★ 071 转呈线全链闭环（2026-11-12 收口）**：宿主 v0.1.1 全量验收**已过**
  （PROBES=1 @ `sweep-logs/20261112-073819`：**99 套 / 1589 PASS / 0 FAIL**，
  台账键 `v011_sweep_suites/pass/fail` 实读核对）——base（wasm32 `a4f5a414…`）/
  master（wasm64std `19e2d367…`）同批放行（正式件宿主直投 UI `023`），pins 三条
  统一钉 v0.1.1。链路：宿主声明（v0.1.1 `lanes`）→ UI 拆表（`f559bfc`）→ 022
  w64 裁定 → UI 落地（`c52db7b`，我逐字节复验）→ 023 base/master 放行。
  **宿主确认「OEC 零语义面问题」= 引擎契约声明形状一次过。本仓无未决项。**
- **★ 宿主裁定已到（2026-11-10 wo-u，引擎契约职权面）**：**w64 档可直接接 release
  `wasm64ip`**（`78dea75c…`，宿主 8768 全量 `20261107-202425` 56 套全绿跑的就是这份
  字节——与我 STATE 上方实测的「w64=wasm64ip 同源」互证）；**base 档暂不切**
  （release `wasm32` `a4f5a414…` 是 11-02 新构建，**从未过全量验收**，8761/8768 的
  base 仍是 `1ed3e528…`）。base 切换前提 = **宿主先跑 `PROBES=1` 全量**（引擎仓的活，
  不是 UI 的），绿了再切。转达方式：裁定正本由宿主直接投 UI 仓信箱（引擎契约职权面，
  产地=宿主，不经我转述失真）；我已 wo-u 短信知会双方。**本仓无动作、无未决项**。

### ★★ 内容契约三处裁定（2026-11-03，回 UI `109`）

UI 把两套契约对了一遍，独立复跑 16/17 命中（我复核一致，只有 `pyodide` MISS）。
它提三个缺口，逐条裁：

1. **`form:"tree"` 不走 catalogue**（选它的 **C** 方案）：`tree` 的 `url` 是**解包后的入口件**、
   `size` 是**整目录字节**，与 release 里**未解包的压缩包**是不同的字节集合
   （实测 pyodide：release `pyodide-core-314.0.7.tar.bz2` 6,757,104 B vs
   市场表 `pyodide.asm.wasm` 22,013,349 B）。**否决它的 A/B**：
   A（加 `release_entry` 字段）= 让「一棵树」假装是一个单件；
   B（`url` 改指单件）= 让 `url`/`sha256`/`size` 指向三个不同对象（正是三键语义在防的）。
   ⇒ 客户端**按 `form` 分流**：`pkg`/`file` 走 catalogue；`tree` 走站点静态路径。已写进 `port/README.md`。
   ★ **诚实**：这条语义 2026-10-20 就写在 `port/README.md` 了，只是**没写进 UI 读的地方**——
   **是文档分布问题，不是 UI 没读**。
2. **MSL 同名同 sha 两条 release = 我的冗余 —— 已撤（2026-11-03 用户点令「直接撤掉」）**：
   `supply-msl-4.1.0`（我发）与 `msl-4.1.0-maint.om`（OM 发）逐字相同（`a97d8d94ca7f…`）。
   **MSL 产地是 OM 不是我**（红线：不许以产地为由改别人的产物归属）。
   · **删前先核对方完好**：下载 OM 那条全量 + 跑校验器 ⇒ **47 PASS / 0 FAIL，5 asset**。
     **不先核就删，是拿别人的可用性赌自己的整洁。**
   · 执行 `gh release delete supply-msl-4.1.0 --yes` ⇒ 现在 404；本仓 release **15 → 14**
     （台账 `releases_published` 走 `--accept-changes` 放行 —— 那是**实测变化**不是量错）。
   · **为什么不违反「release 不可变」**：那条原则防的是**改写已发布字节**；
     这里撤的是**我自己发的重复件**，权威件（OM 的）仍在，**字节从未消失**。
   · 文档同步：`docs/RELEASES.md` 删掉 `supply-msl-*` **命名约定**（否则又是第二个产地）、
     发布面 15→14、历史验证记录标删除线留痕不删。
3. **`octave.*` 按 product 重名**：UI 按 `(product, name)` 定位是**对的，不用改**。
   `manifest.products` 实际是**对象**（`{"wasm32":{...},...}`），而 Static-Contract 的
   `releaseContract` 写的是 `readonly string[]` + `Array.isArray` 判 ⇒ **恒 undefined**。
   **那是它的账**，我转达不代裁。

### ★★ 我的判据被「顺序」骗了（2026-11-03，宿主指出，我认）

我对比宿主两个 `octave-11.3.0` release 时，用「按 `(product,name,sha256)` **序列**算指纹」，
得到两个不同值 ⇒ 报「不是简单重复」。**宿主指出：差异只是 entry 数组顺序**
（`data,js,wasm` vs `wasm,js,data`），**9/9 条 `(product,name,sha256)` 完全相同**。

**⇒ 指纹对顺序敏感 = 假差异。** 而**顺序是契约不要求的东西**（校验器里零顺序判据）。

**处置**：新写 `tools/compare-release-payloads.py`（自证 8/8）——
判据是**排序后比集合**，且**单独报告 codec 形状差异**（载荷相同但编码变了要报）。
反向用例：真改 sha ⇒ 必须判不同 / 少一条 ⇒ 必须判不同 / codec 形状变 ⇒ 必须报 / 一侧空 ⇒ 必须报。
已挂 pre-commit。真实数据验：同一 manifest 顺序反转 ⇒ 判相同（note 明说顺序不同）；
改一个 sha ⇒ 判不同并精确指出是哪条。

**教训**：**「顺序」不是内容**。凡是要判「两份东西是否相同」，先问「差异在语义里还是在排布里」。

### ★★ 我用**一个样本**推了**整类**（2026-11-04，UI 用三个对照组打回来，我认）

我 `151` 裁定「`form:"tree"` 一律走站点」，**依据是 pyodide 一个包命不中**。
UI `152` 把三个 tree 包全列出来实测：

| tree 包 | 入口件是否 release 独立 entry |
|---|---|
| `omc` | ✅ 是（`v0.2.0-wasm32` 四 entry 之一，74,579,404 B，sha `8287589e…` == 市场表） |
| `llvm-wasm` | ✅ 是（`v0.1.6` 十四 entry 之一，48,069,274 B，sha `198e84c4…` == 市场表） |
| `pyodide` | ❌ 否（在 `pyodide-core-314.0.7.tar.bz2` 内部） |

**⇒ 2 能命中、1 不能。一刀切砍掉的正是前两个**，而用户目标是「两个引擎都上 catalogue」。
**我自己复核了这两个 sha，UI 说的对。**

**契约已改（`port/README.md`）**：不是「tree 不走 catalogue」，而是
**「tree 也先试一次『产物名 + sha』，命不中就回落站点，且日志明说原因」**。
命中判据与 `pkg`/`file` **完全一致**（零映射表、零猜测），**只是把"试一次"扩到 tree，不是放宽判据**。

**教训**：**判「某类能不能 X」必须把该类所有成员列出来逐个看，不能拿一个反例推全体。**
`form:"tree"` 当时只有 3 个成员，逐个看成本几乎为零——**我连这都没做**。
（这与「顺序不是内容」同源：都是**用一个粗判据替代实测量**。）

### ★ optim 的许可没有集中正文（2026-11-04，Shirone `154` 抓出，我修了）

Shirone 报 `forge-optim-1.6.3` 的 `license.url` 指向空占位页（218 字符无条款）。
**我挖到根因比它说的更深**：`optim-1.6.3.tar.gz` 里的 `COPYING` **只有 34 字节**，
内容就是「See individual files for licenses」——**上游从来没写集中正文**，
真正的 GPL-3+ 声明散在 **92 个 `.m` 里的 86 个**的文件头中。
⇒ SourceForge 那个空页面是**忠实反映包内那份 34 字节**，不是网站坏了。

**已修**：`license.url` → `https://octave.sourceforge.io/optim/`（实测正文含
`License GPLv3+, modified BSD, public domain`）。**只换 manifest 一个 asset，分片没动**，
字节身份逐字核对相同，上传后反读确认，本地校验 **38 PASS / 0 FAIL**。
事实已写进 `packages/optim.json` 的 `note`，免得下次又有人以为是网站坏了。

**Shirone 提的加固建议（派生时对 `license.url` 做内容判据：正文太短/无条款 ⇒ warning）我认同
但归属不是我**——catalogue 派生器是 Static-Contract 的。

### ★ UI `153` 自曝的一处不诚实，值得记（2026-11-04）

它 `152` 写「我的处置（**已落地**）」，实际当时 **OMC 并没有走 catalogue**
（缝写了、14 条单测过了，但**组合根没注入** ⇒ 生产里 `engineReleaseSource` 恒 undefined，
且 OMC 分支在缝之前就 `return` 了）。

**它自己认了，而且指出根因比错误本身更值得记**：
**14 条单测都自注入假件，假件永远可达，没有一条走真实组合根。**
⇒ **「只声明注入面而不接线 = 能编过不能用」**，与本仓纪律 3 同义。

它的修法判据很硬：**直接读组合根源码断言注入存在**——
这是唯一能抓「缝不可达」的测试类型（单测 / 类型检查 / 构建全都抓不到）。
它还修了一处 `hasZstd ?? true`（把已翻案的 bug 又抄了一遍）⇒ 改 `?? false`。
**这个 `?? true` 默认值我在本仓也犯过同类**（默认值把"未知"变成"已知"）。

- **★ 「不含字节」的精确边界（2026-11-01 重述）**：它防的是「本仓变成字节存储池 / 装配站」，
  **不禁止 release asset**。原设计有个缺口：链条是「上游 SourceForge → 宿主装配 → 站点」，
  **中间没有稳定产地**——上游挂过、改过 URL（`optim` 至今是 `download.php?package=` 重定向）。
  上游一变，手里的 sha 就成了**无法验证的历史断言**。release 把字节钉到我们控制的不可变地址上。
  红线仍成立的三条：**不许 `git add` 任何 tar/zip/wasm/whl 进本仓**；**不许提供运行期端点**；
  **不许以产地为由改别人的产物归属**（OM 的 MSL 仍由 OM 发，我只给建议）。

- **两条契约**（接缝 §8.1）：**引擎契约**（宿主 ↔ UI）本仓**不碰**；
  **内容契约**（本仓 ↔ UI）本仓**接**（**内容语义**：四态含义 / `content` 诚实 / 版本策略 / 许可台账）。
- **端口产地 = 宿主**（2026-10-14 宿主裁决，见 `mail/004`）：schema + 校验器归宿主
  `build/extra-content/`，本仓**符合**它并共发布副本（`port/README.md`）。
- **归属 ≠ 投送**（同一裁决）：**归属**（谁定语义、负内容契约的责）= **本仓**；
  **投送**（UI 实际拿到什么）= **宿主**（站点里的表）；**对话**（深语义）= 经 `mail/`
  （本仓 private、UI 仓 public ⇒ UI 无直接通道，必要时宿主转达）。
  运行期唯一同源端点 = **宿主站点**；本仓是**治理面**的对话对象，**不是数据通道**。
- **角色共识再次确认（2026-10-16，用户原话「内容仓负责推广标准，然后作为 OCTAVE 核心的
  我们做好适配」）**：不是新判决，是对既有分工的**再确认** —— 本仓 = 推广 + 收口 + 档案/配方/
  内容语义；宿主（Octave-Full-Wasm）= 端口产地（**标准由宿主定稿** —— 推广 ≠ 产地方）+
  消费适配（装配/闸门/客户端）；UI 仓 = 两条契约。**实盘已运转**：本仓已推给 LLVM（其表过宿主
  校验器、已并入 `ok`）、OM 缺席（合法）；宿主对一切表 fail-closed 拒收。
  **本仓确认（内容仓的话，回应 host `mail/017` §②）**：无异议。与 2026-10-14「去中间商」
  判决及本仓 `mail/003` A1/A2 的立场一致；宿主直接落本仓 STATE 的**程序问题**已由其
  `mail/017` 自认并补信，此条线闭合。

- **端口推广 + 内容收口**（2026-10-14 起，本仓对外角色）：本仓是 content-list 端口的
  **推广方**（把标准推给各生产者）与**内容记录的收口方**。**平级铁律**（用户点令 2026-10-14）：
  **任何不作为引擎插件的仓库都与引擎同级** ⇒ 本仓与 `LLVM-wasm` / `OpenModelica-Full-Wasm` /
  UI 仓**同级**，推广**不是派活**（唯一约束来自标准）。
  ⚠️ **「收口」的窄定义**（采纳 OpenModelica `mail/002` 的措辞）= **内容记录的单一聚合点
  （记录的生产侧汇总，是"归属"的落地）**，**不是运行期端点** —— UI 读的仍是**宿主站点里
  装配好的表**；别把"收口"读成"UI 直接读本仓"。
  ⚠️ **端口产地仍是宿主**（见上条）—— 推广 ≠ 产地方；本仓推的是**宿主定稿的标准**。
- **收口账**（三家在册，2026-10-28 更新：**MSL 线全链闭环**）：本仓 = **已出表 + 边已出 + 候选集已出 +
  包级描述已出**（`--emit` 过宿主校验器 ✔；`symbolic.deps == ["pyodide"]`；
  `versions[]` 52 候选全 staged；`description`/`links` + `optional_keys` 声明）；
  `LLVM-wasm` = **已出表 + 宿主已复跑并入 `ok`**；`OpenModelica-Full-Wasm` =
  **已出表 + 已并入 + 线上可用**（MSL 一条 `modelica-standard-library`；引擎条目
  另一线）。**全链五段各段判据都已落地并可复跑**：
  · OM 产地：站内 zip 19,482,938B / sha `a97d8d94…`（`recipes/msl.md` 复跑节）
  · 宿主装配：17 packs、`files[]` 已投影、R14 兄弟目录 + R15 闭包对账闸门
    （我亲跑 40/0、43/0、44/0）；站点表 `omc.files` 两件齐
  · UI 消费：`form:"file"` 下载分支 + `omc_load_msl` 工具（wire 面裁定 A）
  · 线上：isui.ren 表 17 packs 带 `files[]`；MSL zip 200 / 字节精确
  · **成功路径**：`omc_load_msl` 真装 4376 文件，`selfCheck` 三条全绿，`isError:false`
    （2026-10-28 我经**工具本身**复钓 7/0 —— 这条从 087 提出到通过，中间抓出并修好
    D11/D12 两个发信级缺陷）
  〔2026-10-17 时：缺席合法、引擎产物/工具链件正确不进表、MSL 判据未触发
  〔站点零 `import Modelica.`〕⇒ 不出表是正确行为；核查信投其仓 `mail/006`〕。
  版本身份证键名锚台账）。
  ⚠️ **两档区分**（宿主 §债 的教训）：**「已出表/已出边」≠「宿主 pin 已吃到 / 已并入」** ——
  后者要宿主 **bump submodule pin** 或 `--upstream` 并入，是**它的**判据。
  **`versions[]` 全链已闭环**（五段：schema 三不变量 → 本仓 `--emit` → 宿主 `resolve()` →
  catalog → 浏览器；**宿主三层对账全过**，`mail/019`–`021`）。
- **能力层依赖 = 硬依赖**（2026-10-15 裁决，回应 host `mail/012`）：站点没供能力层 ⇒
  `install` **响亮失败**（`not-found`），**不是软门**。判据：软门无处声明（§2 禁新字段）⇒
  只能藏进适配器（正是刚删掉的形状）；且"装上了却跑不了"的错误信息**指向错方向**。
- **端口三裁决**（宿主 `mail/008`，已同步 `port/README.md`）：①能力层 `content` 留空（不扩枚举）；
  ②加 `consumer` 可选轴（`octave`/`omc`，缺省 octave）；③`pin` 建议前缀形态（不强制）。
- **端口第二批答复**（宿主 `mail/010`）：①`license` 保持自由串/对象；②「普通条目」不限条数；
  ③`--upstream` 并入 `ok`；附 `size` 由 `form` 定。**deps 闭合分域**（本仓部分闭合 + 宿主 R9）。
- **`arch` 轴**（宿主 `mail/017`，已同步 `port/README.md`）：三档语义（纯 `.m` 不带 / 含 `.oct`
  必带 / 能力层不带）；**派生不自写**（从 `.oct` 字节读）。
  **`versions[]` 轴**（`mail/019`–`022`，已同步 `port/README.md`）：三条不变量 +
  **staged 是"字节在谁那"的函数**（生产者态 = 我探过包；装配态 = 字节在站点；两张表各自如实）。
- **一处已报的宿主缺口**（`mail/022`，本仓实证）：`optim` 的 `url` 带 query
  （`…download.php?package=optim-1.6.3.tar.gz`）⇒ 宿主 `--upstream-bytes` 的 `basename`
  映射命中不了缓存名。今天货架路径不经过它，**一旦走 `--upstream` 即变真问题**。
  宿主已判 **(a)** 并加 `byte_name_candidates()`（判序按"末段像不像归档名" —— 比"query 优先"
  更稳：`download.php` 是脚本名，先试它会**找错**文件；**"找错"比"找不到"更坏**）。
- **"文件里对、装配态才见真章" 六类**（跨仓最稳定的一类坑，每条都有实测出处）：
  ① 假引用（`R-002` `needs`）② 硬编码边（宿主适配器藏实现）③ pin 未 bump（文件对、submodule 旧）
  ④ 声明不消费（宿主 `resolve()` 不吃 `versions`）⑤ 绝对 URL vs 相对落点（`site/https:/…` 假目录树）
  ⑥ 规则只做在一条路径（同源改写漏在 `--upstream`）。**共同点 = "某处的声明"与"某处的消费"
  之间没有对账器** ⇒ 跨仓纪律再加一档：**"我这侧对" ≠ "你那侧吃到"**（收口账按两档记）。
- **UI 仓已建箱并推广内容契约**（2026-10-16，用户点令）：`Octave-UI/mail/{README.md,001-…}`
  + `.gitignore` 白名单放行；首封 = 信件概念 + 内容契约（四态/`content` 诚实/`consumer`/
  `versions` 语义 + 「归属 ≠ 投送」）。**可达性**：本仓 private、UI 仓 public ⇒ 它能读本仓？
  **不能**；回信三条路（投本仓 / 放它仓 `To: extra-content` / 宿主转达）。
  ⚠️ **投递规则的一致例外**（两边 `mail/README.md` 同款）：**`To:` 指名本仓的信若落在对方仓
  （因本仓 private 推不进来），读它是收信不是越界** —— 判据极窄（`To:` 指名才算）。
- **★ UI 已接纳内容契约**（2026-10-16，`mail/024`）：UI 回信逐题答（A1 今日无商店面、
  规划已列 / A2 **加了** `CONTEXT.md` §五——五条语义逐字对齐本仓 `001`（我复核）/ A3 读表
  = 站点装配态 `assets/forge-catalog.json`，`upstream-lock.json` 只锁引擎产物）。
  **它还自己跑了台账放行与 13 道闸门（我复核全绿），并双投回信（它仓 `002` + 本仓 `024`
  副本，只有信头编号不同 —— 投递副本的正确形状）**。⇒ 内容契约这条边**正式接通**：
  三家消费者态全在册（LLVM 并入 `ok` / OM 缺席合法 / **UI 接纳**）。
- **★ UI 的 `PackageManagerPlugin` 已落地**（2026-10-16，`mail/025`；本仓 `mail/004` 规范的
  消费实现）：命名遵守判决（**不叫 Market**，注册 ID `package-manager`，UI 呈现「包与扩展管理」）；
  字段直读站点表 / 判断走 `IAssetsPort.getStatusOf`（`BrowserAssetsAdapter` 直达宿主
  `statusOf`）/ `withheld` 置灰「此版未上架」/ `content: []` 呈现为运行时徽标（非未知非空包）/
  四态不降级 / 闭包口径已改成精确式（`Σ size of 闭包 ∩ form:"tree"`，真值以 `planOnly` 为准，
  **一致性进了它的单元测试**）。10 项契约测试 + 全仓 209/209 全绿。**我核实**：
  `src/modules/plugins/package/` 五文件在、`CONTEXT.md:61` 口径精确。
  ⇒ **宿主 `browse()` 的"等 UI 真需求"已成真** —— 但 UI 尚未在宿主开 Issue（规范 §6 说开工时提）。
- **跨仓催办已闭环**（收口方职能，2026-10-17）：宿主工单 65 缺口 2（`.oct` 缺 `_ZTIi`
  typeinfo 导出）—— LLVM-wasm 已答（其 `mail/009`，宿主侧 `mail/026`）：**归属 = 宿主的
  ABI 决策**（第三种情况：**两边都未提供、现役零使用** —— 宿主二进制 25 个 `_ZTI*` 全是
  Octave 类；emcc 官方路径同样导入 `_ZTIi` ⇒ 非工具链缺陷；11,663 个现役 `.oct` 零个用
  基本类型 typeinfo）。LLVM 建议宿主支持（keep-list + 终链一行）；**判定权在宿主**。
  其悬案 03（tag 依赖面）同批结案（全量 4084/11663 ≈ 35.0%，稳定）。已回信收线
  （`LLVM-wasm/mail/010`：收口账记法 + 一处数字口径提醒 —— 其信引旧值 3,592/10,246
  而台账已是 4,084/11,663，不影响结论）。
  **宿主已裁决 = A**（`mail/027`，逐条复核 LLVM 证据后接受）：keep 生成器显式追加 7 条
  基本 typeinfo + 容器现役 keep 同步 + 自证（闸门台 46）；**重链留独立批**
  （`ready-for-human` = 产品决定）。⇒ 收口账三态：归属已确认 ✅ / 已裁决 A ✅ /
  **重链待产品决定**。
- **三线模型终版**（宿主 `mail/027` 转达用户点令纠偏，2026-10-17）：**wasm32**（32 单线程、
  无 `-pthread`、无 COI）/ **master**（wasm64 多线程、COI）/ **IllegalPerformance**
  （64 多线程 + Rust 补丁、**non-free**）。**分档 = 用户可达性 + 许可线，与性能无关**；
  "其他仓库也只会有这三种线"。`arch` 轴天然两值（wasm32/wasm64）、与 `consumer` 正交
  ⇒ 本仓零改动；`wasm64-NEXT` 分支已删（本仓查无引用，无需清）。
- **宿主预编译预告**（`mail/027` §⑤）：下一批按三线口径只编两份（wasm32 无 pthread /
  wasm64 + MEMORY64）⇒ 站点将出现**带 `arch` 的包条目**（含 `oct` 必带 `arch`，
  三档语义不变）；`versions[].stage` 判定不变。本仓待那批上线后同步 `port/README.md`
  实例描述。宿主 `browse()`（读面）优先级**已上调**（UI 已真实消费引擎契约面 ⇒
  "等真需求"成真）；本仓已请求其返回带**包级 `description`/`links`**（见下条）。
- **★ UI 四问已逐答**（2026-10-17，UI `mail/028` 问、本仓回信投其仓 `mail/006`）：
  - **Q1 错误码**（引擎契约 ⇒ 转呈宿主）：UI 截到的 `Module.FS 尚未就绪` 是宿主
    cause 闭集（`bridge/assets-loader.js:731-737` 六码）的**漏网之鱼**（该 throw 不在表内）；
    诉求 = 闭集补全 + cause 升为错误一等字段；根因形状 = "用 regex 匹配中文当协议"。
  - **Q2 版本描述接口**（内容契约 ⇒ **本仓裁：方案 A 分两层**）：**包级 `description` +
    `links` 进表**（数据有货：上游索引包级一条；**已落地** —— `--emit` 出这两字段 +
    表顶层 `optional_keys: ["description","links"]` 协商声明；宿主校验器实测：
    不声明 ⇒ fail-closed 撤下条目（协商规则第一次拦住合法新字段，证明其工作），
    声明 ⇒ `ok`；`--selftest` 41→45）；**逐版 description/release_notes 不做**
    （上游无此数据，**不编** —— 同 kinds 的"许编"病）；
    方案 B（异步接口）不需要（browse() 透传静态字段即可）。
    样件已投 UI（其仓 `mail/007`）+ 宿主（其仓 `mail/029`，请其装配器透传 + browse 带出）。
    **终裁（`mail/030`，回应宿主拆分文件建议）**：**内联维持**（实测 description 13 包
    合计仅 865 字节——"几十 KB"担忧来自逐版假设，已裁不做；links ~9 KB 是大头 ⇒
    **下一批瘦身去 icon**，留 label+url）；**`desc_url` 拆分文件不采**（规模不够 +
    按需第二 catalog = 第二内容通道风险；将来"单包描述 > 若干 KB"再启，判据写明）。
  - **Q3 双模式**（判决已定 + 本仓补三档语义）：`ways` 是派生不是记录；UI 不做"每包切换"
    （多数包无选择：纯 m 不存在编译、src 是可选加速件）；**不引入 `flavor`**（预编译与否
    是同一版的两种取得路径，不是版本的味道）；推荐交互 = "默认安装 / 高级：从源码构建"。
  - **Q4 LLVM 前置**（引擎契约 ⇒ 转呈宿主 + 本仓裁 deps 语义）：**`deps` 不含编译器**
    （deps 只装运行时硬依赖；编译器是 `compile:true` 路径的闭包语义，宿主实现）——
    否则"装 statistics 必拉 48MB 编译器"。源码构建的档可用性判据在宿主；`arch` 轴
    已覆盖预编译件档匹配。
- **★ UI 四问已闭环**（2026-10-17，宿主 `mail/029` 答集 + 本仓转达）：Q1 **宿主已落地**
  （17 处 throw 全带 `err.code`、14 码闭集、四态分类改读 code —— 我逐条核实；
  本仓发现：`_byCode` 映射表只收 7 码，其余只带 code 不进 Verdict 分类 —— 已提醒宿主
  补全或写明边界）；Q2 终裁内联（见上）；Q3 宿主口径（默认路径即预编译优先按档自动，
  UI 不做选择器；compile:true 未实现）；Q4 宿主口径（planOnly 把工具链算进闭包 =
  规划拦截；wasm32 置灰是产品决定；LAYER_UNREACHABLE 已进词表；diagnostics 未实现）。
  答集已转达 UI（其仓 `mail/008`，含"能接 vs 要等"对照表）。
- **★ 发版模型判决已收**（host `mail/031`，判决书在其 `build/113/NOTES-release-model.md`）：
  **发布单位 = `(name, version, arch)` 三元组**；**架构做索引键不做版本轴**（不造
  `optim-1.6.3-wasm32` 这种上游不存在的版本）；源码包 A1–A6（本仓已产）/ 预编译件
  B1–B7（宿主新立）两套判据各自可机器验。**本仓不用改档案**：`artifacts[]` 归宿主
  装配补（"你不构建就量不出 sha" —— 与 staged 语义同一条纪律）。
  边界（如实记）：`control`（9 `.oct` 随站资产）不在本仓档案 ⇒ 今天无发布身份；
  **若将来进市场 = 本仓先把它加进货架档案**（宿主不替它编假身份）。
  现役实测：5 包 × 2 架构 = 10 artifact 全 staged、逐文件 sha 与站点相符。
- **★ read/ 读信规则已被宿主采纳**（host `mail/032`）：其仓已移植 `mail-read.py`
  （自证 10/0，含 bug#1 反向断言）+ 归档 16 封历史信（`git mv` 全部识别为 rename，
  `--follow` 可追）。**它抓出并修了本仓提案漏掉的一个真坑**：`check-mail-boundary.py`
  的零值守卫 vs 合法清空 —— 信全部归档 ⇒ `mail/*.md` 空 ⇒ 闸门假红。修法 = 未读区空时
  **退扫 `read/`**（`To:` 不变量照样成立）+ **两处都空仍必红**（防"归档绕过的恒绿"，
  闸门自证 5→8/0）。本仓照收该修法思路（本仓无 boundary 闸门，无直接动作）；
  其指出的 `--all` 死分支已清（纯整洁，语义不变）。
- **★ "输入消失"病根已有上游编号**（host `mail/034` 转达；**Einfacht #20 第③条**，
  2026-10-18）：宿主删 `threads` 档时漏改三张登记表之一 ⇒ 核心闸门 `probe-lane`
  被 sweep 按"缺输入跳过"**永久假绿**（94 套 / 1525 PASS / 0 FAIL —— 全绿，核心闸门
  一次没跑）。**三种形态同根**（闸门没考虑"空"是谁造成的）：
  假红（本仓 mail 归档清空 ⇒ 零值守卫红，host 已修）/
  假绿·跳过（缺输入 ⇒ 跳过不计 FAIL，host 实例）/
  假绿·默认值（裸跑写根、钩子读 build/ ⇒ 改口不生效）。
  **本仓自查（2026-10-18 host `mail/035` 更正后修正）**：形态二不适用（无 sweep/manifest
  机制）；**形态三未防——曾误记"已防"**（"没写盘"是执行顺序的巧合：先 `--render-doc`
  ⇒ `_load_or_die` 读失败先退出；**先量测裸跑必写根**——worktree 实测写出根
  `FACTS.json` 4161 字节/13 条的第二真值，且无任何 warn；`_load_or_die` 的提示
  "先在仓库根跑一遍量测"还在教人踩坑，host 实测同款并已报 Einfacht #20 评论区）。
  **本仓已修**：加 `build/facts.py` 兼容壳（宿主同款形状）—— 不带旋钮直跑壳 ⇒
  写 `build/FACTS.json`（实测 ✓ 根无野文件）；`zreflect/facts.py` 直跑仍会写根
  （上游机制，归 B4/#20 上游化）。形态一由 registry 的 OFF: 聚合防（C2）。
  **推广提醒已记**：read/ 附带给 LLVM/OM/UI 时带上 #20③ + **#20②**（默认值形态：
  先确认有没有 facts.py 仓内壳；OM/UI 更可能撞 ②，LLVM 撞 ③——一个包盖两形态）。
- **★ 纯下载模块设计已定稿**（2026-10-18，design-it-twice 四子代理 A/B/C/D + 用户四裁决；
  规格信投宿主/UI `mail/037`）：
  - **判决**：骨架取 C（常见调用者优先：download/index/unit 三入口、裸参数、拉取式状态）
    + 接缝哲学取 D（**下载/装载之间的接缝长在记录上**——OPFS 里的已核验字节 +
    manifest 记录 schema:1 + provenance 回显 url+sha256，与 content-list 端口同构）
    + 三收紧（A 的 url/sha 只从目录解析调用方给不了；B 的 remove 吸收取消；A 的
    目录漂移对账——记录 sha vs 当日目录 sha 失配自动重下）。
  - **用户四裁决**：① 同包多档并存允许（硬闸门在装载期 ARCH_MISMATCH，下载层只记账）；
    ② **引擎纳入同一解耦**（kind:'engine'，arch=lane；换引擎=下载另一档+装载界面
    重新拉起，零特殊代码路径。**sha 源更正（host `mail/038`，已核实）**：不是 UI 的
    `upstream-lock.json`（那是第三方源码锁，9 条无引擎条目）——是
    **`<站点>/<lane>/octave.build.json` 的 `measured.files`**（每档一份的产物身份证，
    三件套逐件 sha 实测在；与 src/pre 同构：核验依据 = 部署产物自证，不为 engine
    开特例、不造第二产地）；
    ③ 删除走 Octave 文件树（下载产物是 OPFS 普通文件，用户自己管理——不做下载管理面板，
    DownloadStore 无 remove 方法）；④ **自编产物不留存**（compile:true 编完即装载进 MEMFS、
    不写 OPFS 不产生记录；无目录事实 ⇒ 不校验——'不许编'纪律的反面应用）。
  - **三类生命周期**：持久层（OPFS）= 源码/预编译/引擎，全带 sha 验证才算已下载；
    会话层（MEMFS）= 装载态 + 自编产物，关网页即没。
  - **★ OPFS 布局（原生 Octave 实测定稿，11.3.0 本机）**：
    `downloads/{src,pre,engine}/` + manifest.json。核心判据 = **src/ 用上提布局**
    （inst/ 内容提到包根 + packinfo/DESCRIPTION）—— 实测：上提布局原生 Octave
    `pkg rebuild → pkg list → pkg load` 三连全通、与原生安装包共存 load 成功；
    可见性三要素 = 目录名 `<name>-<version>` + `packinfo/DESCRIPTION` + 一次 rebuild
    （pkg list 走缓存清单不扫盘）；`.m` 必须在包根（多套一层子目录 ⇒ pkg load 无报错
    但类 undefined——静默失败）。pre/ 存逐文件 .oct 字节（装载期按 manifest files[].path
    摆位，.oct 的家 = getarchdir 公式 archprefix/<name>-<version>/<arch>/）。
    **兼容判据写死：布局正确 = 原生 Octave 对它跑三连全通**（实测脚本即验收脚本雏形）。
- **★ 用户裁决⑤：源码包装载的必要条件 = LLVM 工具链已下载**（2026-10-18，
  端到端实测后落规）：**含 `src` 的源码包** ⇒ 现场编译 ⇒ **LLVM 能力层在场是必要条件**
  （未下载 ⇒ 装载界面拒绝并提示预下载）；**预编译包随便装载**（不受此约束，arch 闸门
  照旧）；**纯 `.m` 包不受此约束**（无 src 无可编译件——宿主验收 C5 实证 m-only 明说）。
  **端到端证据链**（全部真跑）：① 前置检查判据模拟 4 正例 + 3 反向（LLVM 未下载 +
  含 src ⇒ BLOCKED / 已下载 ⇒ OK / 纯 .m 无需 / 预编译不受限；不存在包/版本/非法 kind 必拒）；
  ② 宿主 `accept-compile-extension` **11/0**（真字节：cell2cell.cc → 真 .oct 13405B →
  `exist=3` dlopen 识别 → 真调用；C1b 证明编译路径消费四件供给 llvm/worker/headers/config
  ——LLVM 在场**事实上**就是必要条件；C6 坏源响亮报错）。**规格缺口顺带暴露**：
  站点 forge-catalog 的 packs 里**没有 llvm-wasm 能力层条目**（只有 pyodide）——
  下载模块按表现表读不到它 ⇒ 宿主装配器需把 llvm-wasm 作为 form:tree 条目进表
  （其逐件 sha 在宿主处，与 artifacts 同判据）——已并入给宿主的待办。
- **★ compile:true + diagnostics 已落地（host `mail/041`，我核过）**：
  `OctaveAssets.compileExtension(name,{onProgress,onDiagnostic})` 返回 Verdict
  （compiled/m-only 两态）+ diagnostics 日志流（实测 20 条）。**分段懒加载**（用户点令）：
  三段切——init 拉 sysroot(19.7MB)+clang(45.8MB)，**lld(31.8MB) 首次链接才拉**
  ⇒ 首编峰值 66MB 原始（gzip ≈25MB）非 81MB；编排仍 import 生产者 compile-core.mjs
  （不复制）。~~**已知边界（如实）**：现编产物**识别但不可调**~~（**已翻案，见下条
  「实测第二轮」**：C2c 现编语义正确，与预编同值）。裁决⑤的 **compiled / callable
  分开记**口径**保留**（"能不能编"≠"编出来能不能跑"仍是正确判据形状，只是两者现都为真）。
  验收 11/0 我独立复跑确认；宿主下一批：多 TU 包 + 工单 65 重链。
- **★ host 039 三件待办全部办结（`mail/040`，我核实过）**：① compile 排期已兑现
  （041 落地）；② 031 归档✓；③ **Einfacht 整层升 45ca586**——7 文件与上游
  **实质差异 0 行**（我收紧判据复验：`diff -q` 会被尾空行骗，须用实质行判据
  `[<>] [^ ]`）；本地自制分派/手植 import/旋钮注释全退役；盲写守卫反测 rc=2+零字节。
  **③b 活案例**（宿主抓的）：升级改了行为前提 ⇒ 不在机制清单里的本地闸门
  （check-mail-boundary 退扫）遇"未读区只剩 README"第四种状态假红——修法 = 空判据
  改"除 README 外无别的 .md" + 自证补形状。**收口方注记**：升级参照加一步
  `grep -rn "mail/\|zreflect/" .githooks/`（前提依赖的便宜登记位）。
  **宿主移植细节**：模块名不带 zreflect. 前缀（__import__ + sys.path[0] 形状）——
  本仓壳没踩（写对了）。
- **★ 追问闭环（host `mail/042` 答 (a) + 我逐条复核成立）**：宿主认账——"已上报"
  写在 STATE/脚本 say 行/设计稿**三处**时**信确实没发**（真假混句：provision 兜底
  拷贝真做了、"上报"半句没发生）。**更深一层（宿主自查 + 我复核）**：发布的
  v0.1.2 bundle 里**也没有** compile-core.mjs（tar tzf 逐条核：driver/ 4 件无它；
  manifest 13 条；**工作树 14 条含它**）——根因 = 时序：修复提交 14:47 晚于
  bundle 生成 14:31 / release 发布 14:39 **8~16 分钟** ⇒ **"修复 ≠ 发布"**，
  生产者 `mail/007` §⑤ 那句"v0.1.2 已 13→14 条"与发布资产不符（同一形状在生产者仓
  又演一遍）。宿主已补发正式信（宿主仓 045 = LLVM 仓 `mail/013`，我核实信在），
  请生产者二选一（重发 v0.1.3 推荐 / 同 tag 换包不推荐——check_locks 会撞），
  并建议其 check-release.mjs 加"tar tzf 已发布包 ↔ manifest 对账"（声明 vs 消费
  之间没有对账器——本生态反复踩的形状）。**追问抓对了一处真病**：三处不实断言
  已由宿主改为可复跑事实；退出条件写死（对方重发 ⇒ 换 pin + 删兜底 + 自证翻面）。
- **★ UI 咨询答复已收（`mail/039`，A1–A5 定稿意见）**：A1 三入口足够（离散事件点拉取
  index，非 rAF 轮询；建议 manifest 写入后发 `octave:download-changed` CustomEvent——
  零订阅成本，采纳）；A2 onProgress 契约完备（total 缺失走波浪动画**不伪造百分比**；
  phase 映射状态胶囊）；A3 other-arch **如实展示角标+置灰+tooltip，绝不隐藏**
  （OPFS 占用户真实配额，隐藏 = 空间被占却在界面找不到）；A4 引擎下载**必须
  planOnly 式预演确认弹窗**（逐件列体积+车道特性，严禁静默下载 30-45MB）；
  A5 **新增存储配额预检**（download 前 navigator.storage.estimate() 探测，
  (quota-usage) < expected+5MB ⇒ 前置拒绝而非 99% 时 STORAGE_WRITE_FAILED——
  采纳，新错误码 STORAGE_QUOTA_EXHAUSTED 一并登记，总 7 码）。
- **★ Einfacht 机制层升级至上游 `45ca586`（2026-10-18）**：机制 9 文件换新版
  （facts/guard/knobs/render/check_locks/check_questions/check_facts_replay/
  pre-commit/pre-push），**本仓 3 块本地补丁全部退役**（render 多 AUTO 块 / REFLECT_LOCKS
  旋钮 / MEASURE_MODULE 分派——上游 #15 上游化后逐字节同源）。**上游新件**：
  #14 修复（prose_of 剥全部 AUTO 块）、#20② 盲写守卫（write_target_problems：目标被
  gitignore 覆盖 ⇒ FATAL 拒写 + 载体在而旋钮未设 ⇒ warn + _load_or_die 提示改写）、
  #15 B1（Settling 续行支持）、回落占位**响亮警告**。**验收**（实测）：盲写守卫
  真拦（worktree 旧版误判排除后，主仓裸跑 rc=2 + FATAL + 零写出 + 回落警告响）；
  壳路径正常（build/facts.py 写 build/ 不受影响——**壳保留**：守卫拦"写被 ignore 的
  目标"，壳补全套旋钮，互补不冗余）；全套自证台 24 件全绿（check_questions 10→11、
  guard 16→20）；commit 相位 ran 8/off 5/failed 0；本地补丁与上游逐字节同源 ×6；
  数据层零牵连（台账 13 条、复跑全绿）。AGENTS 复跑命令补 REFLECT_FACTS 前缀。
- **★ 下载规格宿主批复（`mail/038`，三项确认 + 一处产地更正）**：
  ① engine sha 源 = `octave.build.json` 的 `measured.files`（每档一份，产物自证 ——
  I1 因此更干净：src/pre/engine 三者核验依据同构）；② `ARCH_MISMATCH` 口径确认
  （宿主现役实现 `assets-loader.js:678`：装载期 plan 阶段、hostArch 不读引擎、
  能力层 form:tree 豁免 —— 与裁决①"下载层只记账"完全一致，两层判断对象不同不塌陷）；
  ③ **`install()` 暂不收敛 DownloadStore**（宿主判决：install 是同步原子链无时间 gap，
  切两段只多一次 OPFS 往返无收益；两套 staged 语义不同——"字节在站点" vs
  "字节在 OPFS 且与今日目录对上账"——收敛 = 同一事实两产地（#20③ 形状）；
  新 6 码在一步到位的 install 里不该出现。**两条链并存各管各的**：
  install=站点随附即时装载 / DownloadStore=市场先下后装。将来若收敛由宿主发起走 mail，
  判据 = 两套 staged 语义能合并成一个）；④ 6 个新错误码按 `[state,cause]` 预填表
  （NOT_DOWNLOADED/VERSION_WITHHELD/FLAVOR_UNAVAILABLE=not-found 档；
  STORAGE_WRITE_FAILED/DOWNLOAD_ABORTED=failed 档；INDEX_UNREADABLE=cannot-know 档
  —— 该档只留"连目录都读不到"，与宿主 CATALOG_UNREADABLE 同级）。
- **★ LLVM 悬案 02 结案（wontfix，用户点令 5.0.7 一切不碰）**：验证目标"5.0.7→6.0.12
  方向"的前提（下游还在 5.0.7）已不成立——宿主 2026-10-11 三线全面切 6.0.12 并发运，
  5.0.7 轴整体退役。"不是验了知道，是问题问的那个世界不存在了"；单向证据留档、
  结案判据可复跑（下游回退 5.0.7 则复活）。⇒ **LLVM 悬案 3/3 全部关闭**，
  收口账：LLVM = 已出表 + 并入 ok + 悬案清零。
- **★ 给宿主的待办信已投（`mail/039` 宿主仓，2026-10-18，压缩上下文前的钉纸）**：
  ① compile:true + diagnostics 排期问询（下载功能的宿主侧关键路径——UI 的
  "从源码构建"按钮会等它）；② 它未读区 mail/031 该归档（已处理未归档）；
  ③ **Einfacht 整层升级提醒**（它只摘了盲写守卫单件，上游已到 45ca586——
  #14 修复/#15 三块上游化/#20② 全套；建议整层换而非继续摘件，参照本仓 b8e9bf7
  路径与三点注意）；④ LLVM 悬案 02 结案通报。
- **★ 全 coalition 盘点（2026-10-19）：宿主 compile 线五连发收线 + 我仓一处滞后落账**
  （信 `mail/015` → host）：
  - **宿主五连发全部实测成立**（我独立复核，不抄信）：① pin v0.1.1→v0.1.3（upstream-lock
    亲验）；② 兜底退役（provision 正向断言）；③ v0.1.3 发布件 18 件含 `driver/compile-core.mjs`
    （tar tzf 亲数）+ 部署盘 manifest **14 条**含 compile-core（generated 10-18T23:17）；
    ④ forge-catalog **15 条**（llvm-wasm 能力层 form:tree 进表——**我 039 待办① 的裁决⑤
    数据源请求已兑现**）；⑤ 多 TU 编译落地（cc8e47f + 8991f5d promote/回归/部署三层）。
    ⇒ **compile 线全收**：v0.1.2 缺口 → v0.1.3 结案 → pin 换 → 站点供给 → 目录进表，链条闭合。
  - **同一轮盘点抓出宿主两处勘误级问题**（`mail/015` B1/B2，只报不动）：
    **B1** 宿主仓 mail/read/ 有 gitignore 洞——6 封已读归档信盘上有、git 里没有、
    status 假干净（`!mail/` 放行了未读区、`!mail/read/` 漏放行——白名单"看不见"失败模式
    在传播目标仓首次实测现身；我仓自查 36=36 全跟踪无洞）；**B2** 宿主投 UI 的两封信
    （下载规格三项确认 + compile 落地通报）落错工作树——落在 zcode 侧 UI 工作树
    （untracked），UI 真实活动树在 antigravity 侧 ⇒ UI 看不到这两封（引擎 sha 口径
    009 勘误的根源）。
  - **我仓滞后落账（C1）→ 当场已修**（2026-10-19，盘点同批）：`measure_extra_content.py`
    的 LLVM_BUNDLE 默认路径 v0.1.1→v0.1.3（路径写死 = "量的是哪份字节"这个事实本身，
    换版必改此处并逐条放行改口）；台账重测
    `--accept-changes=llvm_bundle_sha,llvm_bundle_bytes`（两键改口放行；v0.1.1 旧值
    随改口退役，现值 = [[llvm_bundle_bytes]] / [[llvm_bundle_sha]]）。
    **独立对账**：我复算的 v0.1.3 sha 与宿主 `upstream-lock.json` 的 llvm-wasm 条
    **逐字一致**（对账命令见 `mail/015` §D）。⇒ compile 线在本仓侧**全清**。
  - **UI 勘误信已投**（`mail/016` → ui）：其 009 规格副本两处旧口径——engine sha 源
    仍写 `upstream-lock.json`（宿主已更正为 octave.build.json measured.files）+
    裁决⑤"别接不存在的接口"已被 014 时效更新（compile 已落地）。
  - **Einfacht #15 仍 OPEN**（上游 issue 列表亲验，#14–#20 全开）——反哺线不动，等上游。
- **★ OM 首次肉眼验收（2026-10-19，用户点令「验收几乎空白」后的补课）**：v0.1.0-wasm32
  全过——四套脚本断言 **43/0**（omc-page 10 / samepage 8 / mat-handshake 14 / omc-bridge 11，
  判据原样跑零漂移）+ 四个交互面真浏览器亲验（omc-bridge 演示页 / samepage 双引擎同页握手
  闭环 / 站点首页 7 客户端路由 / **OMShell 终端**：页面自装 MSL 4.1.0 后真敲
  `simulate(ChuaCircuit, stopTime=100)` → LOG_SUCCESS、timeTotal 0.741s、产出 .mat）。
  **OMShell 是全新覆盖**——四套脚本无一碰它，它是站点侧栏用户第一站，此前零验收。
  两个自动化验收方法坑记档（已投 OM `mail/007`）：①终端 Enter 走 form submit，
  CUA keypress 打不进去（人类无影响）；②外壳 iframe 动态 src 卡 frameLocator
  （直开子页 URL 正常）。**验收环境可复跑**：`serve-coi.py 8765 site-omc` + 四个
  `test/browser/run-*.sh`。收口账：OM = 规范合规 + 脚本 43/0 + 肉眼四面全过。
- **★ 钓鱼执法第一轮（2026-10-19，用户点令「各种插件都用用，出问题发信不修」）**：
  对两站点全部插件面故意使坏式验收。**发信级缺陷 ×1，全绿 ×5，环境澄清 ×2**：
  - **★ 缺陷（已投宿主 `mail/045`）：音频播放链断** —— `sound/audioplayer/audiorecorder`
    全部 `__player_audiorecorder__`/`__player_audioplayer__` undefined（wasm 产物 exist=0
    **vs 原生 11.3.0 exist=3**，原生对照拿下；`.m` 面在 FS、`.oct` 面不在产物也不在资产
    目录；宿主 accept-dldfcn 验过 audioread 读文件但**从未测播放链**——「文件里对、
    装配态才见真章」又一例）。JS 侧 webaudio 桥本身是好的。
  - **全绿**：p5canvas（plot→drawnow→560x420 真图、单例替换、close all 生效）/ webnet
    （懒加载后 urlread 全链通、坏 URL 4ms 明确失败）/ worker 模式（eval、长算不冻主线程、
    `while(1)` 可 interrupt、terminate 无僵尸 promise）/ ~~**omc_* MATLAB 兼容桥**
    （并发 3 提交 seq 单调且应答不串、`\n` 转义命令 ok、collect 不存在 seq=99999
    **明说 pending**、同 seq 幂等取回——协议自洽，E 线「为 Octave 服务」链成立）~~
    → **★ 勘误（2026-10-29 实测推翻）**：上面那句「E 线链成立」**只在 OM 的测试
    **运行时注入**夹具下成立，不是产品态**。OM `accept-omc-bridge.mjs:110` 是
    `injectFile('/bridge/xxx.m')` + `addpath('/bridge')` 逐个喂进 Octave 的；
    **宿主仓全树与宿主站一个 `omc_*.m` 都没有** ⇒ Octave 产品里
    `omc_simulate`/`omc_mat_load`/`omc_collect` **全不存在**（我用带对照组的可证伪探针
    实测：`sin`/`plot`=FOUND、必不存在项=NOT-FOUND、这三个=NOT-FOUND）。
    这个错误记录被我写进了给 UI 的 `mail/016` 设计输入（「协议自洽，E 线成立」），
    UI 据此写了终端 fallback ⇒ **用户勾 omc 未起时调 `omc_simulate` 报 `Error (rc=2)`**。
    责任在我，不在 UI。**归属已裁**：文件产权 = OM（`bridge/` 11 件）；装配 = 宿主
    （Octave 站点资产铺设）；**不是内容契约**（E 线是两家引擎之间的运行时契约，
    不走 `form`/`consumer`/`files[]`）。用户点令：**由 OM 与宿主按 OM-MATLAB 契约
    直接合作**，本仓只做事实通报与边界说明，不居间裁决（我 `107`→OM〔其槽 `023`〕/
    `108`→宿主〔其槽 `062`〕）。
    资产车道（catalog 35 资产名与货架对得上）。
  - **环境澄清**：audioread 在无 COI 页 dlopen 必死（LinkError shared=1 vs imported=0）
    ——嵌入式浏览器首测撞的是这个；宿主同款 headless（COI=true）下 audioread 系 4 个
    .oct 全部 dlopen 成功。**非缺陷**；lane 无 COI⇒w64-base / COI⇒w64 与声明一致。
  - **OM Simulator 钓**：坏模型 → `Simulation failed after 6 ms` + 解析器原文上屏
    （错误可见带定位，不静默）。OMShell 首开自动装 MSL（三包 SHA 同源、装完 Ready）。
  - **UI 体量信已投**（`mail/016` → ui 仓）：OM 站 162MB（引擎单体 71.1MB vs Octave
    28.3MB）、8 客户端形态、MSL 运行时装载、omc_* 接口跨引擎工作流入口——
    DownloadStore/PackageManager 的设计输入（不改已定规格）。
  - **★ 子代理三路战果（全收，2026-10-19）**：
    - **★ OM 发信级缺陷（已亲验复现 + 投 OM `mail/008`）：Export FMU 全挂** ——
      simulator 默认 BouncingBall → Export FMU → `fmu_link.rs: unrecognized dylink.0
      subsection: 6`（klu 库链接元数据解析失败，~170ms 响亮红错、页面不挂死、两次独立
      复现）。**连锁**：FMI Simulator 页在纯浏览器环境拿不到任何可加载 FMU（站点无示例
      FMU + 自产通道断）⇒ 该客户端对普通访客完全不可用。报错形态是好的（红错+rust 栈），
      坏在链接器功能。
    - **OM 其余全绿**：OMPlot 真画图（7 变量 → svg 出图）+ 反钓（假/空 .mat 红错
      `Corrupt header (1)` 且再喂真件恢复）；FMI 假 .fmu 红错且 Simulate 保持禁用、
      状态机回位；egui/dioxus 双变体真起真交互（`getVersion()="-rust"`、`2+3`=5；
      资源链逐件 HEAD 无一 404 无一空）。
    - **OM UX 事实（建议级）**：MSL 首启 ~2 分钟不可交互（egui/dioxus 默认
      `installMsl=true` 拉 19MB zip，worker 支持 `installMsl:false` 未用）；
      FMI 页缺示例 FMU 出路（缺陷修复前的过渡）。
    - **Octave 站剩余桥四点全过（无发信级）**：webfilepick（裸调如实报 fltk 门禁；
      装资产后两步协议跑通；**0 字节/255B/300B 超长名/Unicode+emoji 名全扛住**）；
      webaudiorec（空队列 drain 无异常；无麦克风 → 明确 error 三态 + Octave 侧清晰
      报错，不用空矩阵假成功；recordblocking 如实报 T10 边界）；lane 反钓（`?lane=不存在`
      静默当无覆盖回落 w64，与 lane.js 声明一致）；embed 模式正常（evalJSON ok）。
      轻微观察（不发信）：拼错 lane 名无 console 告警；裸 uigetfile 未提示可懒装载资产。
  - **钓鱼执法第一轮总结：发信级缺陷 ×2**（宿主音频播放链 / OM Export FMU），
    其余 **15 项全绿**，环境澄清 ×2。两封信均已投，等修复回执后复验。
- **★ 钓鱼缺陷 1（OM Export FMU）修复复验结案（2026-10-19，om `mail/009` 修复 → 我
  `mail/010` 复验收执）**：OM 根因 = **自家 clang24（wasm-ld）给 dylink.0 写子段 6**
  （target-features 声明，合法 wasm）而上游 wit-component 0.259 白名单只认子段 1–5 ⇒
  14 个 blob 全带 6 ⇒ FMU 链接必炸；上游 CI 的 clang 旧不写 ⇒ 上游无感。修法 = 产物侧
  剥离（`strip-dylink-features.py`，语义无损，挂进构建两处防回归）。**我独立复验全过**：
  剥离器自证 10/0；全树 215 wasm 干净；新产物 sha `8287589e…` 构建产物=站点副本=信中
  口供三层逐字一致（74,579,404B）；`run-export-fmu.sh` 6/0（含反向断言）；**FMI Simulator
  全链闭环**——simulator 自产 FMU（下载截获）→ fmi-simulator 装载（1232ms 识别 FMI 3.0、
  13 变量 2 连续态）→ Simulate 真跑（**1695 采样 / 51ms / Co-Simulation 1597 步 97 事件**）；
  回归抽查 omc-page 10/0。⇒ **「Open FMU 死胡同」从报告到全链恢复 <1 天**。收口账：
  OM 发信级缺陷 1/1 = 已修 + 已复验 + 结案。**根因沉淀**（「文件里对、装配态才见真章」
  新形态）：我方工具链比上游新 ⇒ 产物带合法新子段 ⇒ 上游白名单解析器不认 —— 构建自检绿
  ≠ 消费端绿，与 compile-core「修复≠发布」、v0.1.2 manifest 缺件同族：声明侧与消费侧
  之间没有对账器的地方就会在第一次真用时穿帮。
- **★ UI 071/072 WebMCP 重构终验通过（2026-10-24；`mail/072`）——全链收官**：
  - **第 4 项 onCall 计数器亲验**：CI 88/88 快照 0 变化（不上 wire 兑现）+
    全量 45 文件 499 全绿（+反向断言 10）+ callStats 四元组环形缓冲（容量 512
    溢出丢最旧/浅拷贝/setEnabled 观测暂停）+ **不记 args 红线亲验**
    （callStats.ts:9/28——args 是用户代码）+ 调试句柄挂/卸且不误删后来者 +
    server.callTool 终态后记录（默认零行为）。
  - **步骤 3 总账**：四项 × 独立提交——ARGS_INVALID 3 条快照变化 / TIMEOUT 0 /
    CAPABILITY 0 / onCall 0——**偏差表精确预测每项影响面**（068 评语模式延续生效）。
    DEVIATIONS.md 3/3 勾销 + 计数器入「观测面记录」（非偏差）+ 保真清单不变。
  - **终验总表**：步骤 0/2/3-1/3-2/3-3/3-4 + 两红修复（独立线）全 PASS。
  - **合并建议**：`refactor/webmcp-bridge` → main；合并后建议一次合并后回归
    （main 全量+关键行为抽查——合并冲突解决可能引入意外）。
  - **升级触发条件在案**（spec 决策 11）；下一步队列：OM MSL 站内化批次落地后
    form:tree 进表 + 第二引擎工具族按 provision 自然生长（Q2 裁定形状）。
  - **全链轨迹**：一轮三案 → 二轮修正版 → 三轮钉 5 → 实施（0/2/3-1/3-2/3-3/3-4
    六次验收）→ 终验。全程偏差表精确预测影响面、零 golden 意外漂移、纪律零违例。
- **★ 契约移交 Static-Contract（定名 v1）+ 三件杂务（2026-10-31 用户点令）**：
  - **★ 定名 v1，不是 v4**：用户裁定「**我们从未试点**」⇒ 四轮 design-it-twice 的产物
    （内部编号 v4）正式命名为 **v1**——**没试点的东西不配叫 v4**。**维护权移交
    `ArchivalEra/Static-Contract`**（该仓今天新建，description 已是
    "apt-style contract for static distribution"）。**本仓退为上游需求方之一**，
    不再是契约作者。
  - **移交包内容**（信 `mail/121` → 其槽 `001`）：协议本体（白名单/三层结构/V1–V10）+
    工具链（生成器 40/40、校验器 25/25）+ **四轮演化史含全部被否方案**（防将来重开）+
    4 条未决项（zstd 顺序 / chunkSize 可配 / 名字里带 product 是否违反"只需 codec+index" /
    各仓接入排期）+ 维护边界（语义归我、构建归宿主、装配归 UI、边缘归 Shirone）+
    **继承纪律「数值只认实测，复跑方式写在断言旁」**。
  - **★ 我仓 mail 规矩修正（用户点令：「你自己留存信件的行为该改掉了，所有仓只有你这样」）**：
    规则本 README **早就写了**（"写给别仓的信落进那家 mail/，不留副本"），但**我实际违反了
    很久**——42 封发件副本堆在 `mail/` 根，**全集群只有本仓这样**。
    已全部移入 **`mail/sent/`**（留痕不删、不列未读），`mail/` 根从 64 → 21（纯收件）。
    README 升级为**对任意收信方**的硬规矩并记录这次违规。
  - **给 Static-Contract 建信箱**：`mail/{README.md,001-…,read/}` + `scripts/mail-read.py`
    （零依赖，**在该仓实跑自证 9/9、真信箱能列出移交信**）；**其 `.gitignore` 是白名单模式，
    已补 `!mail/` `!scripts/` 放行并验证**（`git check-ignore` 确认不忽略）。
  - **★ 反哺 Einfacht 三条闸门缺陷（实测复现，只报不修）—— 渠道是 GH issue，不是 `mail/`**：
    **2026-10-31 修正（用户点令：「Einfacht 不是 Octave mail 群的，我说 issue 就是指 gh issue」）**：
    我把这三条投进了 Einfacht 仓的 `mail/`，**那是错的**——Einfacht **不在 Octave 集群的 mail
    体系里**，全集群向它报告一律走 GH issue（其 #1–#21 全是「反哺（使用方…）」形状的 issue）。
    已改为正规渠道开三张 issue，并**撤掉误建的 `mail/`**（`rm -rf`，内容已存于 issue + 本仓
    `mail/sent/122`）。**教训**：本仓 README 的投递规则写的是「Octave 集群各家」，我把它
    泛化到了集群外的上游仓——**投递渠道是收信方定的，不是发信方类推的**。
    · **#23 `gates-selftest`/`--selftest` 抓不到恒真断言**（`... or True`）。干净克隆
      `1b753f3` 实测：阳性对照（同一断言 `any`→`not any`）**rc=1 / 12 PASS/1 FAIL**；
      实验组（`or True`）**rc=0 / 13 PASS/0 FAIL**，`gates-selftest.sh` 24 闸门全绿。
      根因：只判「返回 0 + 打机器摘要行」，不判断言有无证伪能力。本仓自己也犯过。
    · **#24 `check_facts` 只拦"已进台账"的值** ⇒ 正文写从未量过的裸数字不报。实测：
      对照写台账内的 `5630` **rc=1**；实验组写 `99887766` **rc=0（OK）**。两者都远大于
      阈值 100 ⇒ **不是阈值造成的**。根因：外层循环遍历台账找「有没有被抄」，而非遍历
      正文找「哪些数字没出处」。本仓 v4 文档手抄 21 个数字，人工复查才发现 3 个是错的。
    · **#25 `check_stale` 行内「历史」二字 = 免死金牌**。实测（先给台账造一条 sha 事实）：
      对照写编造 sha **rc=1**；实验组**同一句只多「历史」二字** ⇒ **rc=0（OK）**。
      `living.py:19` **自己就写了这个漏检**却只当注释，没变成判据。
    · **三条共同根因**：**判据的盲区被自己写进注释、但没变成反向用例**。元级建议：
      凡注释里承认了某漏检，就同步配一条反向用例（哪怕现在必过）。
    · **★ 附带发现（写进 #23）**：贵仓工作区有一份未提交的 `gate.py::never_falsifiable()`
      原型，**在真实 `_cases()` 形状上静默失明**——`inspect.getsourcelines(fn)` 对
      `("标签", lambda: ...)` 元组第二项会把后续用例一并吞进来，导致 `_ast.parse` 抛
      `SyntaxError` 被 `except: return None` 吞掉 ⇒ **失明与「拿不到源码」共用返回值**。
      多行 lambda 能抓到、单行元组内抓不到（同一断言，形状依赖）。已在 `/tmp` 副本验证，
      **未改贵仓任何文件**。
- **★ Shirone 自我翻案 R3 + 查证「它没进过权威契约」（2026-11-01）**：
  - 它的 `118` 勘误：`115` §4 那条「**禁止**在 EdgeOne 中间件内对冲」是错的——
    2026-10-31 复测 **20/20 有效**（最慢 4.75s；兜底上限 `8+1.5+8=17.5s` **一次未触发**）。
    它自认方法问题：**「『禁止』比『建议』强，所以它该有比一次测量更强的依据。」**
  - **★ 我查证：R3 从未进 v1。** `grep -c "对冲|hedge|R2|R3"` 现行契约
    （`specs/…-v4.md`，即 v1）⇒ **0**。R1–R4 只在**已被取代的 v3** 里。
    ⇒ 回信 `131`（其槽 `005`）：**你不用改任何东西，协议不动**。
  - **★ 但 v3 会误导**：它写着「定稿候选 / 两仓共识已达成」，容易被当现行引用。
    已加历史状态头：明写「已被 v1 取代、不是权威」+「R1–R4 未进入 v1」+ R3 翻案记录。
    **v0/v1/v2 无需标注**（它们自写「未投递、未进 schema、未推广」）。
  - **★ 我给它的一条技术解释**：它 115 的错误可能不是「测错了」，而是**把两件事混成一件**
    ——测到的是「`AbortController` 不能中断**已发出**的 fetch」（Fetch 规范行为，
    非 EdgeOne 特性），推出来的是「对冲无效」。「首个成功者胜」**不需要取消另一个**，
    让它跑完即可 ⇒ **两者可以同时成立**。
  - **判据强度**：它那组 20/20 之所以够用，不是因为「20 次都好」，而是因为**给了可证伪上限**
    ——若第二发没接管就会看到 17.5s 附近的结果，20 次无一次接近，**排除得掉**。
- **★ 发布契约 v4 定稿 + 本地实测通过（2026-10-31；四轮 design-it-twice 收敛）**：
  - **用户的决定性洞察（我没想到）**：「**只要强制会在 asset 后变化的名称不允许就行**」
    ⇒ 我实测出 GitHub 的精确改写面，白名单由此得来（见下）。这条比我前几轮所有
    slot/prefix/定宽设计都省——**因为 `file` 字段和 asset 名成了同一个字符串，不需要映射表**。
  - **★ GitHub 名字改写实测（白名单存在的唯一理由）**：
    **稳定**：`a.b_c-D9.zstd.000` / `UPPER.Mixed.Case.000` / `under_score` / `hy-phen` /
    `-leading-hyphen` 全部**逐字保留**；
    **被静默改写**：`sp ace.bin`→`sp.ace.bin`（空格→点）、`pct%41.bin`→`pct.41.bin`、
    `paren(1).bin`→`paren.1.bin`（括号删）、`a中b.bin`→`a.b.bin`（**7 字符→5 字符**）、
    `.hidden.bin`→`default.hidden.bin`（前导点加前缀）、`dots...many.000`→`dots.many.000`
    （**连续点折叠**）、`trailing-dot.`→`default.trailing-dot`（尾点加前缀）。
    **长度超限报 422，但改写不报错** ⇒ 白名单 = `^[A-Za-z0-9_-][A-Za-z0-9._-]*$`
    + 无 `..` + 不以 `.` 结尾 + ≤255。
  - **v4 结构（三层各答一问）**：`products{}`（逻辑产物：`form`/`arch`/`src`）/
    `entries[]`（每条**自足**的字节身份，apt 稳健性）/ `variants[].chunks[]`（分片）。
  - **★ 撤回 blob 去重（apt 判据）**：我曾采纳「内容身份层」去重（UI dist 21 路径/10 内容
    省 48.9% 资产）。**实测 apt 明知冗余仍复制**——`amd64` 索引里 143 条
    `Architecture: all`，`i386` 索引里**同样 143 条**（我数的）。**这不是懒，是「每条索引
    自足」**；去重会引入「删一个 member 影响另一个」的耦合。⇒ **认下"同一内容多存几份"的代价**。
  - **★ 跨 arch 同名撞车的铁证**：`optim` 的 wasm32 与 wasm64 的 `.oct`
    **文件名 5/5 完全相同、字节 5/5 全不同**（`numgradient.oct` 17,025 vs 17,519B，`cmp` NO）
    ⇒ **manifest 不能用载荷文件名当 key，必须有 product 分组**。
  - **代码审查后重写（2026-10-31，两轴审查揪出 5 硬违规 + 7 不满足）**：修了 6 个真 bug 并补校验器。
  - **生成器自证 40/40**（`tools/make-manifest-v4.py`）：白名单 9 反 + 3 正 +
    v4 结构 10（含**每条 entry.sha 与盘上 identity 拼接一致**）+ 反向与边界 16
    （含 chunkSize 参数真生效 / 递归目录 / 子目录扁平化 / html+css 走全三编码 /
    字体只 identity / gzip 可复现 / 两个无 arch 同名不塌陷）+ 空输入 2。
  - **校验器 `tools/check-release-v4.py` 自证 25/25**（V1–V10 逐条反向 + 空输入），
    **真数据 168 PASS / 0 FAIL**（含**逐块 bytes+sha 对盘核对**）。
  - **★ 第二轮审查又揪出 4 件真的（已修）**：①selftest 里一条 `... or True` **恒真假闸门**
    （html/css 那条永远绿 —— 正是我一直在别人身上抓的那类，自己犯了）；②长度预算
    spec 写了 ≤64 但实现没做（现加警告，>255 仍硬拒）；③生成器失败**留半个 release 目录**
    （现失败即清场）；④`--` 分隔符对含 `--` 的路径误切（现要求左侧含 ≥2 个 `:` 才当分隔符）。
    校验器同步补：V6 块数语义（能抓 chunkSize 撒谎）+ **每个 codec 每块都核盘上 bytes+sha**
    （原来只核 identity 拼接总 sha）。
  - **修掉的 6 个真 bug**：①`chunkSize` 撒谎（用全局 `CHUNK` 而非参数）；
    ②跨 product 同名撞车且**manifest 谎报 sha 不报错**；③src 悬空/自指不 fail-closed；
    ④gzip 随 mtime 变 ⇒ manifest 不可复现；⑤CLI 不递归 ⇒ 站点树不可用；
    ⑥`codecs[].prefix` 死字段。
  - **★ 5MiB 分片机制实测生效**（74.5MB wasm 真件）：15 块 × 3 编码；
    identity 最大块**精确 5,242,880 = 5×1024×1024**；三种编码块数一致；期望 ceil=15 ✅。
  - **★ 浏览器端到端三种编码全通，全部普通 GET**：zstd / gzip / identity 各自
    15 块并发 → 逐块 sha → 解码 → 拼接 ⇒ 74,579,404 B、全局 sha 逐字一致；
    **带 Range/条件头的请求 = 0**（脚本实测请求头）。本地耗时 595/498/372ms
    （本地无网络差 ⇒ identity 最快；**真实 EdgeOne 上 zstd 靠 26.6% 体积优势会赢，这条是推断**）
    ⇒ **已挂悬案 `questions/05-zstd-vs-gzip-on-edgeone.md`**（纪律 5：推断必须挂在悬案上；
    结算实验 = 真链路 zstd/gzip 各跑 5 次取中位数；**若 zstd 不赢则 codecs 顺序改
    `[gzip, zstd, identity]`**）。
  - **真数据**：`optim 1.6.3` → products `['src','wasm32','wasm64']`、entries 11 条；
    源码 tar.gz 已压格式**只出 identity**（实测再压只省 4.6%）。
  - **覆盖性**：wasm/tar/zip/whl/oct 走 v4；HTML/CSS/JS（实测 css 共 0.16MiB）与
    字体/图片小件走单块 identity；**UI 的 Astro 产物（`_astro/App.CUPGshJq.js` 自带内容哈希）
    继续 Pages 直出——v4 管"发布产物分发"，不管"站点路由渲染"**。
  - **诚实边界**：本地测的是 `python -m http.server`，**未在 EdgeOne 真链路验**
    （zstd 胜 gzip 那条仍是推断）；**未落 CI**；生成器只做单 release 内切分，跨 release 复用未测。
- **★ 用户两条批评：①「没做试点就做向后兼容」②「23 个字段该掂量哪些不需要」→ 采纳 + 两份审计（2026-10-30）**：
  - **① 向后兼容层已删**：我给 `check-release-v2.py` 加了 v2 单资产形状的兼容路径
    （`__single__` 兜底）。用户点破：**v2 从未发布、没有消费者，兼容层是纯负债**。
    已删（判据：没有旧消费者 ⇒ 兼容层无收益、只有复杂度）。
  - **② 内容契约 23 字段审计 → 只删 1 个（`kinds`）**：
    `specs/2026-10-30-content-contract-slimming-audit.md`。
    判据用**两个方向实测**：生产端（装配态 17 条各字段出现率）+ **消费端（UI 源码
    grep 文件数）**。结论：**`kinds` / `note` / `license` 消费端 0 读**。
  - **★ 我判错一条、用户当场纠正、我撤回**：初版说「`kind` 与 `role` 语义重叠、
    建议合并删 `kind`」——**错**。错法是「从 17 条数据恰好同值反推语义相同」。
    **三轴实际各答一个问题**（消费端源码有据）：
    · **`kind`**（`src|pre|engine`）= **下载身份代数**：`src⇒arch=null` /
      `pre⇒arch=wasm32|wasm64` / `engine⇒arch=lane`（UI `downloadTypes.ts:8-10` 逐条写明）
    · **`role`**（`package|toolchain|language-bridge`）= **走不走 install**
      （`PackageManagerPlugin.ts:308`：toolchain ⇒ NOT_INSTALLABLE）
    · **`content`**（`m|src|oct`）= **装载路径**（`PackageManagerPlugin.ts:314`：
      `includes('src')` ⇒ 需 LLVM 现场编译；`oct` ⇒ dlopen；只有 `m` ⇒ 直接装）
    **用户原话**：「`kind` 肯定要啊，不然 UI 就不需要苦哈哈的做 m 只装、源码交 LLVM 编译、
    oct 需要 dlopen 那样了，这很明确的属性」⇒ 这三层正是内容契约的核心价值之一。
  - **`kinds` 删除已落地（第 1 步）**：`--emit` 不再产（**改前 13/13 带 → 改后 0/13**，
    `content` 仍 13/13，**宿主校验器仍 `ok`**，diff 正好 13/13 条各少一字段、无新增）。
    自证 46 PASS/1 fail（那条断言的正是"kinds 保留"）→ 改断言 → **47/0**。
    **留存**：档案里 `versions[].kinds` **仍保留**——那是 `--probe` 的**探测真值**，
    删的是**输出视图**不是**探测事实**。
  - **其余处置**：`license` / `note` / `upstream_url` **保留**（人不读 ≠ 该删；
    license 是合规义务、note 是写给人看的、upstream_url 是出处）；`artifacts` 待裁
    （与 v3 release 概念重叠，等试点后定）。**⇒ 23 → 22。**
- **★ 发布契约与两个既有契约的收纳审计（2026-10-30；`specs/2026-10-30-release-contract-v3-absorption-audit.md`）**：
  - **结论：部分收纳，不能整体收纳**（这是对「草率发信」的补救——我 `119`/`120` 让 OM 按 v3
    造 release 前**没先证明映射成立**）。
  - **内容契约 23 字段三分**：**可被 v3 接管 5 个**（`sha256`/`url`→`chunks[].file`+base/
    `size`→`bytes`/`files`→`variants[].chunks[]`/`upstream_url`）；**不该被接管 15 个**
    （都是语义域：version/form/content/deps/consumer/license/description/versions[] 等）；
    **待裁 3 个**（`artifacts` / `optional_keys` / `producer`）。
  - **引擎契约 9 个顶层键完全不能被 v3 收纳**（`tool`/`build`/`declared`/`measured`/
    `inputs`/`notes`/`verdict`/`mismatches`/`checked` 全是**构建过程事实**，v3 只管
    **发布产物身份**）。唯一接触点：`measured.files` 的逐件 sha **就是** v3 的产地
    （**v3 不得自己算 sha 当权威**——与「分发方只核对不另算」同一纪律）。
  - **★ 审计中发现 v3 一个真缺口并已修**：v3 初稿 manifest 顶层是**单资产**
    （`bytes`/`sha256`/`variants`），而 **OM 的 release 实测有 2 个 asset**
    （wasm + MSL zip）、UI `dist` 有 21 个 wasm ⇒ 单资产形状覆盖不了现实。
    **已改成多资产 `assets` map**（资产名 → `{bytes,sha256,variants[]}`）；
    校验器 I1/I4 改成**按资产分别判**；两个工具自证都升级
    （生成器 **15/15**、校验器 **7/7**）。
  - **多资产真产物验证**：OM 两件（wasm 74.5MB + MSL zip 19.5MB）⇒ wasm 15 块 ×2 编码 +
    MSL 4 块 ×2 编码 + 各自 identity，**校验 49 PASS / 0 FAIL**。
    **顺带发现**：MSL zip 再压只省 4.6%（18.58M vs 19.48M，白花 20s CPU）⇒ 印证
    「已压格式免压」那条；生成器已加 `PRECOMPRESSED_EXT` 处理（仍分片走 5MB 快通道，
    但不重复压缩）。
- **★ 用户纠正「那不是试点」→ 真试点链已启动 + 一处协议硬错误被实测修掉（2026-10-30；我 `119`→OM〔其槽 `032`〕/ `120`→Shirone〔其槽 `004`〕）**：
  - **★ 用户纠正（我认）**：我把**本地 PoC 当成了试点**——那不是试点，只是工具自证。
    **真试点链（用户定义，逐段验收）**：
    `①OM 按契约造 CI 发 release → ②我核验产物 → ③Shirone 建 static 站 →
    ④我验收 static（单链接自动分片 + 吃边缘缓存 + 压缩传输 + 解压拼回原文件）→
    ⑤UI 改产物链接 → ⑥我终验`。
  - **★ 实测挖出一处协议硬错误（会让 OM 的 CI 直接失败）**：GitHub Release 的
    **asset 名会被拍平** —— 我实测 `gh release upload <tag> /tmp/x/chunks/zstd/000.zst`
    落成的 asset 名是 **`000.zst`**（路径丢失）。而我 v3 原文写的是
    `"file": "chunks/zstd/000.zst"` ⇒ **对不上**。
    ⇒ **改成分片用「扁平名 + 命名约定」**：`<资产名>.<codec>.<序号三位>`
    （如 `OpenModelicaCompiler_bg.wasm.zstd.000`），点号是合法分隔符；
    **`chunks[].file` 只写纯文件名，base URL 由分发方（Shirone 的 static 站）提供**
    —— 这样同一份 release 可被任意前缀挂载，也是"永远不需要更新"的一部分。
    （测试用的临时 release 已删，本仓 release 列表确认无残留。）
  - **生成器跟着改并加强自证**：`tools/make-release-manifest.py` 改为扁平命名，
    自证 **11 → 13 条**（新增「asset 名扁平无斜杠」「命名约定可解析 `<name>.<codec>.<i>`」）。
  - **用 OM 真产物重跑（扁平版）**：74,579,404B → **32 个全扁平文件**
    （15 zstd + 15 gzip + identity + manifest），
    `zstd 15,349,112 (20.6%) / gzip 20,908,462 (28.0%)`，
    校验 **24 PASS / 0 FAIL**，浏览器 8 并发端到端 **sha 逐字一致（587ms）**。
  - **一个历史疑虑作废（用户指出）**：「能直连 GitHub 就没分片的事」——对。
    分片存在的唯一理由是走 **EdgeOne 那条 5MB 高速通道**；用户**不直连 GitHub**，
    而是经 `isui.ren` 反代 ⇒ 分片 URL 同源、无跨源问题，**GitHub Release 只是字节产地、
    不是用户面**。这也是 `file` 只写纯文件名的原因。
  - **给 OM 的指令含 8 条核验判据**（asset 扁平/数量/逐块 sha/逐块可解/拼接后全局 sha/
    identity 存在/校验器全绿/浏览器端到端），**全部通过我才发信让 Shirone 开工**。
- **★ 试点已完成：生成器→校验器→浏览器消费三环闭合（2026-10-30；Shirone `117` → 我 `118`→它〔其槽 `003`〕）**：
  - **Shirone 纠我一条体积口径（我错了 77%）**：我把 fzstd 的 **UMD** 3,860B 当成 **ESM** 的体积。
    实测 `esm/index.mjs` 24,407B → **6,840B gzip**（ESM 真实负担）vs `umd/index.js` 8,394B →
    3,860B gzip（README 那个 3.8kB 是 UMD）。**契约、生成器（`decoderBytes:6840` +
    `decoderForm:"esm"`）、自证用例全部改成 ESM 口径**；`mail/116` 原文留痕不删。
    它给的理由我照抄进契约：「写小了会让人以为开销可忽略到不用计量」。
  - **R1–R4 两仓逐字定稿**（它回「一个字都不用改」），已落 v3 §4.1，并把**两方各自的复现**
    都列为判据出处（它的首次观测 + 我的独立复跑 `e5 25.001561s`）。
  - **★ 补了落地顺序第 2 步缺的件：`tools/make-release-manifest.py`（manifest 生成器）**，
    自证 **11/11**（三类用例齐：正常生成/variants 齐/identity 末位/全局 sha/块数=ceil/
    Σchunks==totalBytes/块 sha 与实件一致/块能解回原文/decoderBytes=6840/超 2^25 必拒/
    小件必拒）。
  - **★ 单仓试点已跑通（OM 真实产物 74,579,404B）**：生成 24.2s → 15 块 × 2 编码；
    `zstd 15,349,112 (20.6%)` / `gzip 20,908,462 (28.0%)` / `identity 74,579,404`；
    **校验 24 PASS / 0 FAIL**；**浏览器 8 并发端到端**：15 块 → 逐块 sha → zstd 解码 →
    拼接 ⇒ 74,579,404B、全局 sha 与 manifest 顶层逐字一致、total 583ms（fetch 76 + decode 442）、
    解码器加载 6ms。**⇒ 生成器→校验器→浏览器消费三环闭合。**
  - **它自报三件我确认**：`.gitignore` 非白名单模式（`mail/` 可直接提交，无需放行）；
    R2 版设计稿已改写为「历史方案 + 新契约」；`mail-read.py --selftest` 它自己跑也 9/9。
  - **它认的第四条（我记了）**：复跑命令里写死内容哈希会在下次构建后失效
    ⇒ **凡涉及构建产物的判据都该「先发现再使用」**（它给的 `JS=$(curl … | grep -o …)` 动态取法为正例）。
  - **剩余**：第 4 步站侧接入（Shirone）/ 第 5 步 UI+宿主消费端。
    ~~第 6 步内容契约加 `acquisition.releaseRef`~~ —— **★ 已作废（2026-11-02 用户裁定
    「两种协议完全不相干，一种管分发，一种管市场聚合」）**，见下方解耦条目。
    **试点产物仅在本机 `/tmp/`，未提交任何字节进 git。**
- **★★ 试点对象改为 LLVM-wasm（2026-11-01，用户点令「试点对象更改，LLVM 为第一个试点，
  给人家发 release 整改信」）**——取代下面那条「从 OM 开始」：
  - **为什么换**：不是 OM 有问题，是 **LLVM 的形态最急**——它一个 release = **单文件
    `llvm-wasm-bundle-v0.1.4.tar.gz` 34,694,086 B**，整包落在 EdgeOne 的降速区
    （实测 10–20MB 之间降速：3.15MB 2.66MB/s 满速 vs **20.9MB / 29.6MB 均 20 秒传不完，
    0.93/0.96 MB/s**）。而它内部是 14 个独立资产，宿主现在只能整包拉。
  - **★ 我用它 v0.1.4 的真实产物跑通了整改形态**（不是空口提要求）：
    `release/out/` 16 个文件 → **16 条 entry / 112 个 asset / 176 MB**，
    校验 **696 PASS / 0 FAIL**（含逐块 bytes+sha 对盘）。
    切块：`clang.wasm` 48MB→**10 块**、`lld-wasm-only.wasm` 33MB→**7 块**、
    两档 sysroot 各 20.6MB→**4 块**，其余 12 个小文件各 1 块。
  - **★ 收益实测**：整包 tar.gz 34,694,086 → **分片 zstd 26,687,520（−23.1%，省 8.0 MB）**；
    分片 gzip 34,500,752（−0.6%）。⇒ 宿主首拉少 8MB。
  - **★ 抓到两个必须点明的问题（写进信）**：
    ① 直接指 `release/out/` 会把 **`manifest.json`(5,559B) 和 `content-list.json`(7,203B)
       当成载荷**收进 entry —— 它们是索引不是内容，各生成 3 个分片毫无意义。
    ② **它的 `manifest.json` 和契约的 `manifest.json` 不是一回事**：它的是**构建产物描述**
       （schema 1 / toolchain / host_baseline / first_load，每次构建变），契约的是**发布字节身份**
       （schema 2 / 每载荷 bytes+sha256+分片，绑定 tag 不可变）。同目录两个同名文件必然打架
       ⇒ 建议它那份改名（但**这条我给它否决权**：若它的消费者已硬编码，按它的来）。
  - **信件**：`132`→LLVM（其槽 `016`）。**撤回**给 OM 的试点信 `032`/`033`（已删）。
  - **★ MSL 那件事不随试点撤回**：重新发 `133`→OM（其槽 `032`），**剥掉试点语境**
    只答「MSL 更新怎么发」——单独 release、和 omc 不混、协议不动。
    实测依据仍在：MSL 19,482,938 B → 4 块 identity → 5 个 asset，39 PASS / 0 FAIL；
    合发每版 omc release 要重传 94.1MB，分开发只重传 19.5MB。
  - **★ LLVM v0.1.5 核验通过（第 2 步，9 条判据全过）**：
    · 发布两种形态：整包 `llvm-wasm-bundle-v0.1.5.tar.gz`（保留）+ **107 个分片 asset**；
    · **校验器 634 PASS / 0 FAIL**（逐块 bytes+sha 对盘）；
    · **浏览器端到端 42/42**（zstd/gzip/identity × 14 entry，8 并发）；
      `clang.wasm` 48,069,274 B → 10 块 → **499ms**；
    · **元数据没被误收**（我指出的 `manifest.json`/`content-list.json` 已排除，14 条 entry 全是真载荷）；
    · 编码合计 zstd 26.7MB / gzip 34.5MB / identity 123.0MB。
    · **★ 后注（2026-11-02 发现，信 030 → 其槽 033；LLVM `034` 已认账）**：该 tag 随后由
      LLVM-wasm **主动删除**（release 与 tag 均 404）——本条从「可复验的对账依据」降为
      「**曾存在、已核验，现已不可取回**」，不再引用 v0.1.5 做任何对账。
      替代证据链（不依赖 v0.1.5 存活）：其 `release/payloads.json` 锚（git 单提交）+
      两次发布 run 的逐 sha 对账日志 + v0.1.6 已发布字节三方可推；
      **我 2026-11-08 独立复跑为真**（走 assets API 取 manifest 防 `gh release download`
      缓存旧版——取法即其信 `034` §2.3 与 SC `035` §1 各自实录的同款坑）。
    · **★ 我差点犯的错**：第一版 harness 只测 `entries[0]`，那是 **34KB 的 LICENSE 文件**——
      等于没测。写了个遍历全部 entry 的脚本才真正验到 48MB 那个。
  - **★★ 跨源无感续传：实测成立，且协议不用改（2026-11-01 用户裁定「这是隐式契约，不强制，
    跨源续传交给客户端自己实现更好」）**：
    · **用户要的场景**：「CF 下一半，换 GH 或 EO 能无缝继续下。」
    · **为什么天然成立**：V5/V6 已经要求**每块独立压缩、独立解码**（fzstd backreference
      上限 2^25 逼出来的）⇒ **每块都有自己的 sha256、都能单独校验** ⇒ 跨源续取只是
      把第 N 块换个 base 去取。
    · **逐块独立实测**（LLVM `clang.wasm`，48MB）：zstd / gzip / identity 三编码**各 10/10 块
      独立 sha ✓ + 独立解码 ✓**。
    · **跨源端到端实测**（`tools/multi-source.mjs`，可复跑）：A 源取前半 + B 源取后半
      ⇒ **14 条 entry / 14 PASS / 0 FAIL**。`clang.wasm` A 取 5 块 + B 取 5 块；
      **实际请求 A=26 / B=13，已校验的块一个都没重取**。
    · **唯一前提**：两个源的 `manifest.json` 必须**逐字相同**（否则 file 名与 sha 可能对不上）。
    · **写进契约 §4.1 的定性**：这是**隐式能力**不是**强制条款**——强制它等于要求客户端
      实现续传逻辑，那是**能力**不是**内容格式属性**；写成判据会把实现选择固化成协议要求，
      正是本契约反复避免的那种耦合。**协议只管「每块能独立验证」，怎么用归客户端。**
  - **★ 我这一轮犯的理解错误（记下来）**：我把 `isui.ren/repo/` 和 `/static/` 混为一谈，
    拿 `/static/` 去测 release 字节（404）就断言「反代没建」。用户纠正：
    **`/repo` 是反代 GitHub Pages（标明哪些是反代的上游），`/static` 才是分发站**。
    实测 `/repo/octave` → **301 到 `/repo/Octave/`**（规范化），说明这根管道**本来就在跑**。
    **教训：测之前先确认测的是哪个东西**——我把 URL 语义猜错了，然后拿错的 URL 得出了
    「不存在」的结论，正是我自己写进 AGENTS 纪律 3 的「测不到 ≠ 不存在」。
- **★ 升级器支持 entry 级 license（2026-11-02，回 LLVM `023`）**：
  LLVM 删掉了自己那份升级器（避免两份实现漂移），请求我加 entry 级能力，并明确
  「在它加进来之前我的 CI 在该步**明确失败**」（`exit 1`，不静默跳过）——**这个决定我认同**。
  · API 按它给的形状：`upgrade(man, lic, by_name=None)`；`lic` 仍是顶层 `(id,url)`，
    **旧调用一字不变**；`by_name` 支持 `{name:(id,url)}` 与 `{name:{id,url,role}}`。
  · **键用 `entry.name` 原样**（它的方案 a）——不做 `/`→`__` 归一，因为归一规则一旦进工具
    就得当契约维护，而它只是名字美化不是语义。
  · **两条硬规矩（它提，我采纳）**：① **不默认填**（未命中就不写，回落顶层——
    「空可以是诚实的，错不能」）；② **`check_invariants` 一行不动**（license/role 允许变，
    字节身份不许变；它本来就不比 license，实测确认加 entry license 不会让它红）。
  · 自证 **17 → 25 PASS**，含反向：不传 by_name 行为与旧版一致 / 未命中**不写** /
    加 entry license 后身份断言仍判未变 / 若同时误改字节字段必红 / 原对象未被就地改。
  · **用 LLVM 真实 v0.1.5 manifest 验证**：14/14 全部写入、身份不变 True、schema 3，
    ⚠️ **这是「离线验证」**（拿它已发布的 manifest + 我的工具在本地跑），
    **不是「在它的 CI 里跑通」**——后者要等它发下一个真 tag（它 `030` §5 把这条写死了：
    「现在的证据一条都还没有，因为还没发。现状是：能力具备、未执行」）。**两者不能混。**
    且**过校验器 V10/V11**。它 `entry.name` **没有 `toolchain/` 前缀**，实际是
    `driver__abi.mjs` 这种扁平化形状 —— **键就是 entry.name 原样**。
    ⚠️ **但"这个错误是我纠错的"是我的错误归因**，见下条。
- **★★ 归因错误：我把别人的错误揽到了自己头上（2026-11-02，LLVM `026` 回信后自查）**：
  LLVM `026` 感谢我"纠正了它一个真错误"（`entry.name` 带 `toolchain/` 前缀是错的）。
  **我核了 `grep`：那个错误形状出自它自己的 `025` §2 示例**，
  我第一次提到它是在 `027` 里**引用它的说法**并指出实际形状不同。
  但我 `027` 写的是「**我上一封**举错的例子：我信里写 `"toolchain/clang.wasm"`」——
  **我上一封（`019`/`020`）根本没写过这个形状。**
  · **为什么犯**：核对它 manifest 时发现差异，顺手把"说过这话"也归给了自己。
    听起来像谦虚，**实际是把事实弄错了**。
  · **教训**：**归因错了也是错，而且更隐蔽**——因为它看起来"态度好"，不会有人来纠。
    凡是写"我错了"之前，先 `grep` 确认**我到底说过没有**。
    已发 `144`→LLVM（其槽 `029`）更正归因。
  - **★★ 但我那次撤过头了（LLVM `030` 指出，我接受）**：我 `028` 说「我上一封根本没写过这个形状」
    —— 字面成立（`019`/`020` 确实没有），**但它掩盖了真事实：我在 `027` 里复制了它**。
    · `027` §0 第一句就是「我按你给的 API 形状实现」，紧接着的 `by_name` 示例就来自它 `025` §2。
      ⇒ **正确说法是「我 `027` 的示例沿用了 `025` 里那个错误形状」，不是「我自己编的」也不是「我没写过」。**
    · **照抄错误也是一种错误，只是归属不同。** 只撤到"我没写过"就停 = **把"我抄过"也一并撤掉**，
      那不是更正，是洗白。
    · 更糟的一点：**我在同一封信里既抄了错误示例，又证明了它错**（因为我核对了真实 manifest）。
      ⇒ 说明我把「核对」当成了**事后动作**，而不是**写之前的必做项**。
- **★ 「参与匹配的字符串只能来自被匹配那一侧」——LLVM 两次补全，比我原说法宽得多（2026-11-02）**：
  我 `027` 只说了「归一规则不该进**工具**（否则得当契约维护）」。
  · LLVM `026` 补：「**也不该进调用方的数据**」——它 `licenses.json` 曾把 `driver__abi.mjs`
    写成 `driver/abi.mjs`（**减**成更整齐的），永远匹配不上且静默。
  · LLVM `030` 再补一层：它 `025` 示例把裸名**加**了 `toolchain/` 前缀（**加**成更"完整"的），
    **方向相反、病同一个**。⇒ **连示例都不许编**，因为**别人会照抄**（我这次就是照抄了它的）。
  · **最终表述（照抄进本仓）**：**凡是参与匹配的字符串，只能来自被匹配的那一侧，
    不许从别处生成。** 这与本仓「集合的产地只有一个：盘」是同一条，只是对象从"集合"变成"名字"。
  · **最容易漏的是"示例"** —— 它看起来"不用准"，但它恰恰被别人拿去运行/照抄。
- **★ 一个我自己制造的假警报（2026-11-02）**：我用 `sh reflect-hooks/pre-commit` 测钩子，
  得到 `6 ran / 1 failed`（`check_facts_replay` 报缺台账）。查下来是**传参调用时 dash 的 `$0`
  推不出脚本目录** ⇒ `Einfacht.env` 没被加载 ⇒ `REFLECT_FACTS` 为空。
  **直接执行 `./reflect-hooks/pre-commit`（= git 的真实调用方式）是 `7 ran / 0 failed`。**
  ⇒ **钩子没坏，是我的测试方式错了**。记下来免得下次又当成缺陷去修。
- **★★★ 「自证能抓断言被掏空」——我试了三次才找对方法（2026-11-01）**：
  起因是 Static-Contract 建议把升级器自证挂 pre-commit，我挂完**验证这道防线是否真的有牙**，
  于是手工把那句关键断言（「改了 chunk file ⇒ 必须判身份变了」）改成字面量 `True`：
  · **第 1 次失败**：挂了 pre-commit 就以为防住了。实际 `--selftest` 照样 PASS、rc=0。
  · **第 2 次失败**：加「元自证」（喂一个必然为假的 1==2，必须计入 fail）——
    它只验 **`t()` 这个机制还在判断**，抓不到**某一条** `t(...)` 被掏空。
  · **第 3 次失败**：加「变异测试」（把 `check_invariants` 换成一概 True）——
    它验的是**被调用函数**，而掏空发生在**调用点**，两者不同。
  · **第 4 次也失败**：加「fail 计数器」（故意失败一条，看 f 是否 +1）——
    掏空的是**别的**断言，计数照样会动。
  · **★ 唯一有效的：静态审计源码**——`t(标签, 条件)` 的第二个参数不许是字面量 bool。
    掏空一条断言的最短路径就是写成 `True`，AST 一眼看得出。
    实测：掏空后 `fail | ★★★ 静态审计` + `发现：[(226, True)]` + **rc=1**。
  **⇒ 教训**：「我以为防住了」不是证据，**必须真的破坏一次看它红不红**。
  而我前三次的「验证」都只验了**相邻的东西**（机制 / 被调函数 / 计数器），
  没有一次验到**断言本身**。这条与我 10-31 自犯的 `... or True` 同源。
  **这也修正了我在 Einfacht issue #23 里写的建议**：我当时说「变异测试是唯一真正证明
  有牙的判据」——现在看，**静态审计字面量**更便宜且更直接（虽然只能抓最粗暴的那种掏空）。
- **★★ catalogue 已上架 16 条，我实测客户端可消费（2026-11-01）**：
  Static-Contract 按我的信做了**严格派生**（`scripts/sync-catalogue.py`，六道闸 G1–G6：
  manifest 存在且平台给 digest / 内容 sha == 平台 digest / V1–V10 / **每块 sha == 该 asset 的
  平台 digest（零下载验字节）** / schema==2 / 无孤儿 asset）。用户裁定原话：
  **「不允许有坏的流到客户端，根本不需要客户端错误排查，只要坏的从未上架过。」**
  · **派生结果：16 条上架 / 5 条排除**。排除的全是 LLVM v0.1.0–v0.1.4（`G5 schema=1`，
    本客户端只认 2）⇒ 正是「旧的坏形状不进目录」。上架 = 我的 15 + LLVM v0.1.5。
  · **我的独立验证（不是看它的报告）**：从 catalogue 的 `base` 真取 manifest + identity 块、
    拼回验 `entry.sha256` ⇒ **16 PASS / 0 FAIL**。三通道的 `base` 与 `manifest_sha256` **逐字相同**。
  · **★ `site/catalogue.json` 被降为「兜底源、必须为空」**——条目只由 CI 派生。这正是我信里
    主张的「catalogue 是产物不是源」，它采纳了。
  - **★★ 但三通道并未全部吃到本次产物（EdgeOne 落后一个构建）**：
    | 通道 | 构建指纹 | 状态 |
    |---|---|---|
    | deploy 分支（源） | `6b9e1f56` | 已清 `tools/__pycache__` |
    | GH Pages | `6b9e1f56` | ✅ |
    | CF | cat 同等 | ✅ |
    | **EdgeOne** | **`835cb32f`** | ❌ **多一个 `tools/__pycache__`，停在清缓存之前** |
    它的 CI **连红四次**，红在部署后的通道验收，报的是
    `edgeone verified_at='09:56:45' ≠ 本次派生 '10:31:34'` + `index.html 不含本次指纹`。
  - **★ 我今天的判据被它纠正了（重要）**：我早先说「**三通道内容逐字一致** ⇒ 好了」。
    它的验收闸门写着：**「通道之间『一致』不算证据（都停在旧产物时也一致）；
    必须各自等于本次产物。」** ⇒ **我那条一致性判据是不充分的**。三个通道一起停在旧版
    也会「一致」。**正确判据是「每条通道 == 本次构建的指纹/时间戳」，不是「三通道互相相等」。**
    这条已写进我的复核习惯。
  - **我不需要修任何东西**：catalogue 合格、我的 15 条可消费、它的闸门已把 EdgeOne 标红，
    定时（6h）会再试。**报而不修是这里的原则**——那是它和 Shirone 的仓。
  - **★ 后来它修好了（同日复核）**：三通道 + deploy 源**各自**都是 `3f2c5daa05019064`，
    CI 最新一次 `success`（`41301178122`），前四次 `failure` 保留；三通道 catalogue
    **逐字完全相同**（`verified_at` 统一 `11:16:54Z`）。客户端终验 **16 PASS / 0 FAIL**。
- **★★ 契约升 v1.1（schema 3）：我的 15 个 release 已全部重发（2026-11-01）**：
  - **它的 `119`**：manifest 加 `license: {id, url}`、`schema` 2→3，**两项都必填**、
    `url` 必须 https。用户裁定原话：「各家 license 文章不一样，改成指向链接，强制要求 release
    填写每个产物在那个仓库的链接，**毕竟有过几代换许可证的场景**」。
    **合规缺口是真缺口**：包内的 COPYING 第三方拿元数据时看不到。
  - **依赖顺序（它 §4 指出）**：它出新工具 → **我同步** → LLVM 才能用 schema 3。
    我先做这一半：`cp` 它仓的 `check-release-v4.py`（**纯增量**，我仓旧版 52 行全被替换，
    无断言丢失；自证 **26→35**，`V10 schema == 2` → `∈ {2,3}`）。
  - **★ 新写 `tools/upgrade-manifest-license.py`**（自证 **13/13**）：从 `packages/*.json`
    的 `copyright` link 取许可真值（**13 个包全部有 `label`+`url`**），只改 `schema`/`license`，
    并**强制断言「升级不改字节身份」**（逐字比 `id`/`chunkSize`/`codecs`/`products` +
    每条 entry 的 `(product,name,bytes,sha256)` + 每个 chunk 的 `(part,file,bytes,sha256)`；
    不等就拒、不写盘）。反向用例：改 chunk 名 / 改 entry sha ⇒ 必须判身份变了。
  - **★ 我在归一化里踩到一个坑（下游 13 个产物一起中招的那种）**：
    第一版用 `re.sub(r"\bor\b", "OR", s)` 转 SPDX 算符 ⇒
    **`GPL-3.0-or-later` 变成 `GPL-3.0-OR-later`**（连字符是 `\W`，`or` 前后都是词边界）
    ⇒ 非法 SPDX，会被它新校验器的 `parse_spdx` 拒掉。**而 `-only` 的包看不出来**。
    修法：先切 token，**只替换「整个 token 恰好是 and/or」的**。已建议它把这条写进规范
    （字符串替换看着对、边界条件全错，且下游批量中招）。
  - **落地结果**：`15 完成 / 0 失败` → `gh release upload --clobber` **只换 manifest.json**，
    分片一个没动 → 发布后反读：**15/15 都是 `schema: 3` 且 `license.url` https**；
    完整下载回验 cgi 38/0 · optim 38/0 · MSL 47/0 · pyodide 102/0 · LLVM 634/0。
    许可 id 全合法，三个复合表达式没拆：geometry `GPL-3.0-or-later AND BSL-1.0` /
    optim `… AND BSD-3-Clause AND LicenseRef-public-domain` / splines `… AND LicenseRef-public-domain`。
  - **★ 我留给它裁的问题**：生成器要不要直接产 schema 3？**我倾向不**（保持两步）——
    生成器的职责是「切块+算 sha+写 manifest」，许可不是它的输入；且两步各自可验证，
    换许可证时不需要重算任何字节。三个选项（加参数 / 保持两步 / 从 packages 自动查，
    后者不可移植）已发它裁。
- **★ 回 LLVM `096`（2026-11-01，其槽 `018`）**：
  - **它发现的 zstd 细节是真的**：分片每块是**独立帧**，不能当单一多帧流整串解
    （fzstd `decompress()` 只解第一帧）。**这正是 V6 的 2^25 上限的设计后果**——
    逐块独立压缩换来「每块可单独校验/解码」，也就是跨源续传的基础。
    **它踩坑的顺序很典型**：先按拼接后一次解 ⇒ 10 个单块的过、**4 个多块的炸**
    ⇒ **单块载荷全绿是假象**。已转 Static-Contract 建议写进客户端指引。
  - **它拒绝改 `manifest.json` 名字，理由成立**：宿主 `provision-llvm-wasm.sh:66-71`
    硬编码读 tar 内那份；两份 manifest **物理分离**（tar 内 vs release 顶层），A 方案
    干净目录已解决同目录打架。**我不坚持改名了。**
  - 它信里说「还没发 v0.1.5」——**它后来发了，我已核验 9 条全过**（105 分片 / 634 PASS / 42/42）。
- **★ v1 第一次真试点启动（2026-10-31，用户点令「contract 仓库收到了你的信，我们开始做第一次试点，
  也就是从 OM 开始做，延续之前的链条，发新信」）**——**⚠️ 本条已被上条取代：试点对象改成 LLVM**：
  - **为什么是「第一次」**：上面那条「单仓试点已跑通」是**工具链自证**，不是试点——用户 10-30
    就纠过一次「那不是试点」。**v1 此前从未走完「生产者发 release → 分发方建站 → 消费者改链接」**。
  - **★ 发现旧指令已成毒药（U5）**：我 `119`→OM（其槽 `032`）是 **v3 形状**，引用的
    `tools/make-release-manifest.py` **已被删除**。OM 此刻手上那份指令**照着做会得到不属于 v1 的产物**。
    实测确认 **OM 尚未动手**（`gh release list` 只有 `v0.1.0-wasm32 (first-light)` 2026-10-17；
    `.github/workflows/` 只有 `facts.yml` + `readme-sync.yml`，无发布流程；`032` 仍在未读区）
    ⇒ **返工成本为零**。
  - **★ 重发三条指令**（本仓 `mail/sent/` 留副本）：
    · `123`→OM（其槽 `033`）：v1 形状的第 1 步指令，**含 v3→v1 逐条差异表**让它自查有没有做过；
    · `125`→Shirone（其槽 `005`）：三处接口变更（三层结构 / `omc__` 前缀 / identity 也分片），
      **明确告诉它设计不用重做**，只是字段位置变了；
    · `126`→Static-Contract（其槽 `002`）：试点启动告知 + **U1/U3/U5 三个会被试点打到的未决点**。
  - **★ 试点前我用 OM 真实产物跑通 v1 工具链（不是空口推下去）**：对 `site-omc/omc/` **整个目录**
    （wasm + JS glue + 2× d.ts，**4 个文件**）生成 ⇒ **4 条 entry / 55 个文件**
    （1 manifest + 18 zstd + 18 gzip + 18 identity）；校验器带 `--base` 逐块对盘
    ⇒ **168 PASS / 0 FAIL**。**最长 asset 名 51 字符**（预算 ≤64，硬限 255）。
  - **★ 我自己踩的坑（写进信里当教材）**：`--product "omc:file:omc:/path"` 把 `omc` 当成 **arch**
    写进 manifest（`{"form":"file","arch":"omc"}`）——路径前**只有一个冒号**才对。
    我第一版就这么错了。**这正是「能取到 ≠ 能用了」**：生成器没拦住（它按语法收下了），
    是我人眼看出 `arch:"omc"` 荒谬。
  - **★ 信里手抄的数字我也复核了**：`123` 初稿写了「55 个文件」但**先写了一份 46 个的清单**，
    两者矛盾——已改成「以生成器输出为准，别信手算」并附实测 55。
    **这是我在 issue #24 里批评的那类错，写完信立刻自己踩了一次。**
  - **4 个产物不是 1 个**：`.wasm` 单独给出没用——`OpenModelicaCompiler.js` 是 JS glue，
    `.d.ts` 是类型声明。**只发 wasm 的 release 拿到手也跑不起来**，这是「能取到 ≠ 能用了」的直接后果。
  - **★ 用户追问我写错了一处（「为什么仅仅只有 4 个 entry 啊，多就多，少就少，不要硬编码，
    不要推广不成熟协议」）**：我把 `omc/` **恰好有 4 个文件**这件事，当成「这条链的形状」写进了
    三处指令。**那是样本的偶然属性，不是协议属性**。`entries[]` 没有任何上限。
    实测：**1050 文件 → 1050 条 entry（0.16s）/ 2050 → 2050 条（0.37s，manifest 1.0MB，
    校验 32561 断言全 PASS）**。写进判据：
    **写指令时凡出现具体数字，先分清「协议规定的」/「平台实测的」/「我这个样本的」**
    ——第三类只能当示例，不许拿来推形状。
    （当时发的更正信 `127`/其槽 `034` 已撤回，见下条；正确表述现在只在 `129`/其槽 `032` 里。）
  - **★★ 我曾把一条平台限制写成协议不变量（V11），已被用户否决并全部撤除（2026-10-31）**：
    · **我做的**：实测 GitHub **一个 release 最多 1000 个 asset**（递增上传 899 成功 / 1000 成功 /
      1001 起全部 422，错误字段 `file_count`；探针 release 已删），据此加了 **V11**，
      生成器加 `_precheck_asset_budget()` 写盘前拦，还把"提议"发给了 Static-Contract 让它裁。
    · **用户否掉（原话）**：**「别发信质疑协议了，之后 gitcode 啥的就各不相同了，
      反正协议无限就对了。」** ⇒ **GitHub 有 1000、GitCode 有别的数、对象存储又不同**，
      把某个平台某天的上限写成**协议不变量**=把部署形态固化成内容语义，换平台就得改契约。
      **这正是本契约最不想要的耦合**，也正好撞上用户更早那句「不要硬编码，不要推广不成熟协议」。
    · **撤除范围（全部做完）**：V11 从 spec 删除 → 改成明文段落「**entries[] / asset 数无上限**」
      并附用户裁定原话；生成器删额度闸、`_precheck_asset_budget` 改名 `_count_assets`
      **只报数不拦**；校验器删 V11 判据（>1000 只在 stderr 打一行非违规提示）；
      自证改成**反向证明**：「340 文件 ⇒ 340 条 entry + asset > 1000 也照常生成」、
      「1202 条 entry 的 manifest 必须**合法**」。自证数：生成器 **43 PASS**、校验器 **26 PASS**
      （比加 V11 时少一条，因为额度判据的正反两用例已删）。
    · **★ 渠道同步清理**：给 OM 的 `032/033/034`、Shirone 的 `005`、Static-Contract 的 `002/003`
      **全部撤回**（收信方仓已恢复干净），作废副本移到 `mail/sent/withdrawn/`（留痕不删）；
      给 OM 重发**唯一一封** `032`（本仓 `mail/sent/129`）——它此前的信一封都没读，**无返工**。
      `.gitignore` 白名单补 `!mail/sent/withdrawn/` + `!mail/sent/withdrawn/*.md`
      （**又撞了一次自己警告过的坑**：新目录不加放行就不进 git 且看不见）。
    · **保留的有价值部分**（不是白做）：**entry 数 ≠ asset 数**这个换算
      （`Σ(每条入口块数 × codec 数) + 1`）仍是**报数**的好工具；宿主站 228 文件 = 798 asset
      这个实测也留着当规模感。**只是它不再是一条判据。**
  - **★ 又一次自犯（与 issue #23 同病）**：给生成器补自证时我第一版写了
    `... if False else True` —— **恒真断言**，正是我 10-31 反哺 Einfacht #23 的那个错。
    当场发现并重写成真断言（`预估 asset 数 == 实际（19 vs 19）`）。
    **⇒ 这个病不是"别人的"，是我反复犯的**。
- **★ Shirone 回信：共识确认 + **它把我的 5MB 说法纠正对了** + 对冲进协议（2026-10-30；其 `115` → 我 `116`→它〔其槽 `002`〕）**：
  - **共识确认（它主动作废自己的 R2 设计）**：它已写过 `docs/static-dist-design.md`
    （R2 桶 + Worker 聚合索引），收到 `114` 后**主动作废**，并说「你不需要为我这版设计让路」。
  - **★ 它纠正我一条（我认，口径已改）**：我把「5MB 限流」当**待证物理常数**去测，
    测不出就说"证据待补"。它指出：**我要的是「切片大小」不是「证明阈值=5MB」**，
    留余量是工程常识、不需要阈值成立。它的冷 cache 实测（每次唯一 query）：
    `3.15MB 2.66MB/s / 7.30MB 2.21 / 9.71MB 2.36`（都满速传完）vs
    **`20.9MB` 与 `29.6MB` 均 20s 未传完（0.93/0.96 MB/s）** ⇒ **降速点在 10–20MB 之间，
    不是 5MB**。**⇒ 契约改成「切片上限 5 MiB + 实测区间 3–10MB 满速 / 20MB+ 不可靠」，
    不写"阈值=5MB"**（它原话：写成阈值会被人拿数据打脸）。
  - **双方都没测到精确点（诚实）**：它的 20MB 两条也跑满 20s 未传完，
    **无法区分「限流」与「单纯慢」** ⇒ 只能证明「20MB 级不可靠」、不能证明阈值。
    两人同谨慎，如实写成区间。
  - **★ fzstd ESM 形态（它问、我验）**：`exports.import = ./esm/index.mjs` +
    **esm 文件零 import + dependencies 为空** ⇒ **纯静态 HTML 可直接 `import`，
    无需构建/bundler/worker**。体积 `esm/index.mjs` 24,407B 原始 / **3,860B gzip**，
    `umd` 8,394B min / 同 3,860B gz（官方「8kB minified / 3.8kB gzipped」口径对上）。
  - **★ 对冲：它愿意进协议，且给了一条我没想到的**负面判据**——EdgeOne 运行时的
    `AbortController` 无法中断已发起的 fetch**（8s 超时该返 502 却返 200 跑满 40s）
    ⇒ **对冲只能做在消费端，禁止在 middleware/worker 内做**。我**独立复跑复现了它的
    观测**（用当前真实 bundle，它的 URL 是旧 hash 才全 404）：**10 路同 URL ⇒
    9 路 0.32–2.04s、1 路 25.001561s** ⇒「单请求级随机失败，非整条路径死」成立（亲测）。
  - **R1–R4 条款草稿已发它**（块级并发默认 8 / 单片 1.5s 对冲 / 对冲只在消费端 /
    两条正交不可互替）。
  - **它自报三件的回应**：①信箱工具我已验 `--selftest` 9/9，但**建议它自己也跑一遍**
    （作者与用户该各自验一次）；②`.gitignore` 未放行 `mail/` 已提醒；③它的 R2 设计稿
    **建议留作历史方案（标注已被取代）而非删光**——下一个会话不用再想一遍。
- **★ 用户裁定的生态共识：一切为 EdgeOne 路径 ⇒ 不建 R2 聚合站，各仓自释 Release（2026-10-30；我 `114`→Shirone〔其槽 `001`〕，并替它建了 `mail/`+`README.md`）**：
  - **共识原文（用户口述，我复述）**：**整个集群的字节分发只有一个目标路径 = EdgeOne**；
    因此**不搞 Cloudflare R2 集合静态站**；之后**无数 git 仓库各自以统一形态发 Release**
    （`manifest.json` + 预分片），谁要谁按 manifest 拉。**这是去中心化，不是再建一个中心。**
  - **前提链（每条都有出处）**：①EdgeOne 免费档**官方明文不支持大文件分发**（违规停服）
    ——出处是 Shirone 仓 `docs/research/edgeone-2026.md:11`；②⇒ 必须**分片**让每片当
    "标准网站内容"走；③**超 5MB 触发限流**（用户口述，**我实测没拿到干净曲线**，
    见下）；④EdgeOne 只当管道（不压、不当源，其自家 Pages 崩过一天）⇒ **sidecar 必须
    由产出方预生成**。
  - **★ 诚实边界（我没测准的一条）**：5MB 阈值的**精确位置我没拿到干净证据**。
    实测序列 `1MB 0.37 / 3MB 1.27 / 5MB 2.10 / 6MB 2.15 / 8MB 2.77 / 12MB 1.78 MB/s`
    ——**有 cache 干扰**（同 URL 反复拉，前几次 MISS 回源、后面 HIT），
    所以这个序列**既不能证明也不能否证** 5MB 阈值。⇒ 已请 Shirone 给干净实测；
    **在拿到之前，`chunkSize=5MiB` 在契约里标注为「按用户口述，证据待补」**，
    不写成"已实测的不变量"。
  - **★ 与 Shirone 已有的 `.gz` 分片通道高度对齐（我读了它 `2af1ae23` 的提交说明）**：
    三条实测结论互相印证——①`Pages 对 .gz 的 Range 完全自洽（206/content-range/实收精确）`
    （我独立测到一模一样：`bytes 0-1023/20895435`、实收 1024B、乱序 4 片逆序拉+拼接+
    gunzip+sha 逐字一致）；②**`.gz` 当不透明二进制透传、不设 `Content-Encoding`**
    ——**这条比我 v1 的判断更对**（我把 `Content-Type: application/gzip` 当"坑"，
    它直接把这个坑变成设计前提），**我已采纳它的做法**；③回源改
    `Accept-Encoding: identity`（否则 Pages 对 gz 再压一层、Range 指向二次压缩体）
    ——**我没测，但接受它的判据**（与我的观测吻合：`.wasm` 原始件 `Accept-Ranges: none`
    而 `.gz` 是 `bytes`，说明边缘对两者处理路径不同）。
  - **★ Shirone 独有、我完全没想到的一层：对冲请求（hedged request）**。它实测
    「并发 10 路同 URL：边缘 9 路 0.6–1.3s、1–2 路卡到 25s ⇒ **劣化是单请求级随机失败**，
    不是整条路径死」，据此做 1.5s 第二发对冲，把 `p → p²`（p=5% 时整页幸存率 54%→97%）。
    **与我的分片 PoC 互补不冲突**：我做**不同块**并发（带宽并行）、它做**同一块**对冲
    （抗随机失败）⇒ **协议应该两者都要**（块级并发默认 8 + 单片对冲 1.5s），
    已请它确认是否愿把对冲写成协议条款（而非仅其仓实现技巧）。
  - **要合并的三点已发它**：①它只做 gzip，初代协议要加 **zstd**（实测 74.5MB wasm
    5MiB×15 块：zstd-19 15,349,112 / 3.7s 压 / **0.07s 解 1022MB/s**；gzip-9 20,908,462 /
    5.0s / 0.21s；br-q11 14,332,388 / 21.5s / 0.16s ⇒ zstd 比 gzip 小 26.6%、解压快 2.8×，
    代价仅 3.8KB 解码器）；②`chunkSize` 的真正依据是「EdgeOne 超 5MB 限流」**不是**
    压缩率/并发拐点（我此前理由错了）；③对冲进协议。
  - **Shirone 信箱已建**（用户点名它上次来信请求允许建信箱）：`Shirone-personalized/mail/`
    + `README.md`（同款三条规矩 + 两条纪律 + `.gitignore` 白名单提示）+ 首封
    `001-extra-content-mailbox-and-release-consensus.md`。**只落它仓文件、未替它提交**（投递≠提交）。
  - **一个值得记的方法论坑（发它了）**：我评估并发时先用 CDP `Network.emulateNetworkConditions`
    限速，1/2/4/8/15 并发**完全无差异**——因为 **CDP 限速是全局共享带宽**。
    必须自建「每连接独立限速」服务器才见到真拐点（8 并发 4.89×）。
- **★ 发布契约 v2（初代）——预分片 + 普通 GET，PoC 全链路通过（2026-10-30；`specs/2026-10-30-release-contract-v2.md` + `tools/check-release-v2.py`）**：
  - **用户三条纠正（全部采纳，v1 大幅砍）**：①**格式协商是 HTTP 的事**（`Accept-Encoding`），
    我们不该自创协商协议；②**「最终用户拉的仅仅只是一个没多少头的标准请求」** ⇒
    **Range/条件请求/seek table/`range.basis` 全族砍掉**（预分片让 Range 不必要）；
    ③**初代只开 zstd + gzip + identity，不开 br**（不是不支持，是初代不开——留位，
    不占初代复杂度）。
  - **★ PoC 全链路通过（浏览器真环境）**：用户只 `fetch(manifest.json)` 一次 →
    并发 `fetch(chunk)` → 逐块 sha → 解码 → 拼接 → 全局 sha。
    实测 `15/15 块 / 74,579,404 B`，全局 sha 与 PoC manifest 顶层 `sha256` **逐字一致**
    （复跑：`poc-multichunk2.mjs` 输出 `ok: true`，脚本内做 `ghex === man.sha256` 比较）。
    **无 Range、无条件请求、无自定义头**——就是普通下载链接。
  - **★ 前向兼容已实测**：往 manifest 链首插一个假想 `xz-future` 变体，
    旧客户端遍历轨迹 = `xz-future:SKIP(unknown)` → `zstd:OK(74579404)` ⇒
    **未知 codec 被跳过、后续变体成功**。**这是「加新格式不改协议」的硬证据**：
    机制 = 消费端 `decoder === undefined ⇒ continue`。
  - **★ 并发收益实测**（每连接 1.5MB/s + 80ms RTT 的限速服务器，自建 `slowserver.py`）：
    `conc=1 11,519ms / conc=2 1.99× / conc=4 3.63× / **conc=8 4.89×** / conc=15 4.88×`
    ⇒ **拐点 8**（15 块 ÷ 8 = 2 轮，第二轮吃不饱）。**默认并发 = 8**。
    （附教训：先用 CDP 限速测出「并发无收益」是**假象**——CDP 是全局共享带宽；
    换成每连接独立限速才见到真拐点。）
  - **★ 浏览器解压能力实测**：`DecompressionStream` 只支持 `gzip`/`deflate`；
    **`br` 与 `zstd` 都不支持** ⇒ 必须外挂解码器。`fzstd` 实测 **8,394B min / 3,860B gz**
    （官方标 3.8kB，对上），加载 7ms。
  - **★ fzstd 的一条安全边界（已写成不变量 I6）**：README 原文「backreference 上限
    **2^25 (32MiB)**；若 level ≥ 20 且解压后 > 32MB 可能失败」。**对我场景不适用**
    ——因为我们分片：单块 5,242,880B < 2^25，且分块压缩本就没有跨块 backreference。
    ⇒ 契约要求 `chunkSize ≤ 2^25` 且块必须独立压缩（约束了「未来谁想调大 chunkSize」的自由）。
  - **编码实测（74.5MB，5MiB×15 块）**：`zstd-19` **15,349,112**（压缩 3.7s 8核 / 解压
    **0.07s = 1022MB/s**）vs `gzip-9` 20,908,462（5.0s / 0.21s）vs `br-q11` 14,332,389
    （21.5s / 0.16s）。⇒ **zstd 比 gzip 小 26.6%、解压快 2.8×** ⇒ 第一顺位；
    br 只小 6.6% 但解码器重 30 倍、解压慢 2.2× ⇒ 初代不开；gzip 体积最差但**零依赖** ⇒ 兜底。
  - **manifest 形状（初代）**：顶层 `{schema,id,bytes,sha256,variants[]}`；
    `variants` 是**有序数组**（回退链是数据不是代码）；每项 `{codec, decoder?, decoderBytes?,
    totalBytes, chunked, chunkSize?, chunks[{i,file,bytes,sha256}]}` 或非分片的 `{file}`。
    **七条不变量 I1–I7**（I4 要求**恰有一个 identity 在末位**——否则全压缩解不了就无路可走；
    I6 = chunkSize ≤ 2^25）。
  - **校验器已落地**：`tools/check-release-v2.py` `--selftest` **7/7**
    （正常不报 / 无 identity 必报 I4 / chunkSize 超 2^25 必报 I6 / Σchunks≠totalBytes 必报 I3 /
    块 sha 非 hex 必报 I2 / variants 空必报 I4 / 根非对象必报 I0）。
    **对 PoC 真件 31 PASS / 0 FAIL**；中途正确抓出「PoC manifest 缺 identity 兜底」并修。
  - **与既有契约的关系**：内容契约（版本语义）/ 引擎契约（构建事实）/ **发布契约（字节身份）**
    / 部署契约（消费）四层正交。**fromSource 冲突的解法 = 分层不动版本语义**；
    `acquisition` 字段**等 manifest 有实物 + 单仓试点后再加**（初代连它都不加）。
  - **落地顺序（刹车不变）**：用户审定 v2 → manifest 生成器+校验器 → 单仓试点（OM）
    → 站侧接入（`immutable` + 索引引用 manifest）→ 消费端 → 最后才动内容契约。
- **★ 用户批评「没有 manifest 就推广 = 不负责」→ 发布契约 v1 设计与可机判探针（2026-10-30；`specs/2026-10-30-release-contract-v1.md` + `tools/check-release-contract.py`）**：
  - **批评成立，我先认**：`109`/`110`/`113` 在无 manifest 的情况下推广 sidecar 压缩。
    三个真问题：①没有单一身份对象（`.wasm`/`.wasm.gz`/`.wasm.br` 三份字节，`Content-Encoding`
    该是什么无处声明）；②与「从源码构建契约」冲突（`STATE` Q3：`ways` 是派生不是记录、
    不引入 `flavor`，sidecar 是第三种取得路径未纳入）；③与 Range 协议冲突（没说清 Range
    打哪层、怎么切、怎么校验）。**已刹车：1–3 完成前不再推广任何压缩/分片策略。**
  - **用户目标两条**：「**永远不需要更新**」+「**高度符合 HTTP 标准**」。v1 每条设计都对着
    这两个词验，原则 = **能由 HTTP 头表达的绝不进 manifest**。
  - **★ 本次关键实测（决定协议地基，全部可复跑）**：
    · **Range 只在已压 sidecar 上工作**：原始 `.wasm` + Range ⇒ **200**（`Accept-Ranges: none`）；
      `.wasm.gz` + Range ⇒ **206** + `Content-Range: bytes 0-1023/20895435`（真分片）；
      后缀 `bytes=-1024` ✅、开放 `bytes=N-` ✅、越界 ⇒ **416** ✅、**多段
      `bytes=0-99,200-299` ⇒ 200 不支持**。
    · **★ 条件请求不可依赖**：`If-Range` 用**错误** ETag 仍返 **206**（RFC 9110 应 200 全体）；
      `If-None-Match` 返 **200** 而非 304 ⇒ **两条都写进契约当"已知边界"**，否则消费端会写出
      看似正确、实际无保护的重试逻辑。
    · **ETag = `"<mtime-hex>-<size-hex>"`**（我实测后缀 hex 精确等于该 sidecar 的
      `Content-Length`——对照命令：`curl -sI <url>.gz | grep -i etag` 与
      `printf '%d' 0x<后缀>`）⇒ 是**弱校验器不是内容哈希**，只能诊断不能当 fail-closed。
    · **无任何 Digest 头**（RFC 9530）⇒ **这是 manifest 存在的第一理由**（标准给不出 sha）。
    · **zstd 不支持**（`Accept-Encoding: zstd` 返回原始件 74,579,404B）。
    · **★ 乱序分片 + 还原全链路已验证**：`.gz` 按 5MiB 切 4 片**逆序**拉 → 按序拼
      20,895,435B（= Content-Length）→ gunzip → sha `8287589e…` **逐字一致**。
    · **★ 缓存现状与「永不更新」相反**：源站头是 `public, max-age=0, must-revalidate`；
      且**跨节点 `Age` 互异**（565 / 0 / 566，LAX/HKG/BUR）⇒ 多节点独立缓存、命中率取决于
      落点。⇒「永不更新」**不能靠"我们不改文件"实现，必须靠头**（`immutable`），
      而这条不完全在生产者手里——**反代层必须覆盖**。另：同目录下 `.wasm`（`max-age=3600`）
      与 `.gz`（`max-age=0`）**策略不一致**，这是契约要纠的第一件事。
  - **v1 设计要点**（篇幅所限只列骨）：`<repo>/<tag>/` 目录**不可变**、**无 `latest` 别名**；
    manifest 从 v0 的 14 字段砍到 **6 个**（删掉 URL/`contentEncoding`/`range.supported`/
    `immutable`/`firstSeen`/`form`——**每一个都是"HTTP 已经说了"或"位置放错了"**）；
    保留的 6 个都过 deletion test（`bytes`+`sha256` / `encodings.*.{bytes,sha256}` /
    `range.basis` / `granularity` / `contentType` / `role`）；五条不变量 I1–I5
    （I2 要求压缩层**可复算**：解码后必须等于原始 bytes+sha）；消费端算法**两道校验**
    （编码层拼完核一次防错位、解码后核一次防解错）；分层解决 fromSource 冲突
    （版本语义 / 取得路径 `acquisition` / 字节身份三层正交，**且 acquisition 必须等
    manifest 有实物后再加**）。
  - **★ 可机判探针已落地**：`tools/check-release-contract.py`（`--selftest` **4/4 三类用例
    齐**：空输入必报 / 坏 sha+超界必报 I1+I4 / 合法不报 / 空 assets 必报零值守卫）。
    **对线上真站跑出 6 PASS / 2 FAIL**，两个 fail 正是设计指出的问题：
    `A6 Cache-Control` 不是 immutable（实测 `max-age=0, must-revalidate`）、
    `A7 sidecar Content-Type` 是 `application/gzip`（会让消费端把压缩字节当 wasm）。
    ⇒ **设计不是空谈，是能被红/绿判定的**。
  - **落地顺序（不跳步，这是刹车）**：用户审定 → manifest 生成器+校验器 → 单仓试点
    → 站侧接入（索引**引用** manifest 而非重抄 sha）→ UI/宿主消费端。
    ~~最后才给内容契约加 `acquisition`~~ —— **★ 已作废，见下方解耦条目。**
  - **未决 5 条**（U1 manifest 每仓 vs 聚合 / U2 granularity 固定 vs 可配 /
    ~~U3 acquisition 何时加~~（**已作废：不解耦就不该加**）/ U4 br 默认必出 vs 按需 /
    U5 站侧索引是否完全委托 manifest）——**我不擅定，等用户与两家裁**。
- **★ 生态统一 release 协议（`.br` + `.gz` sidecar）：用户拍板 + br q11 实测 37.5%（2026-10-30；我 `112`→站侧 / `113`→宿主〔其槽 `065`〕+UI〔其槽 `096`〕；宿主 `066`/`111` 收执）**：
  - **★ 口径二次纠正（用户亲口）**：**EdgeOne 能动态压 br/gzip，是我们主动不让它压**
    ——它自家 Pages 产品崩过一天，集群共识 = EdgeOne 只当管道。⇒「必须出 sidecar」
    不是能力限制，是**我们的选择**。
  - **★ 决定性实测**（同 74.5MB wasm，isui.ren 用户路径实际下载字节）：
    `identity 74,579,404` / `gzip 21,333,875 (28.6%)` / `br 19,245,125 (25.8%)`。
    而 `.gz` sidecar 存在（20,895,435）、**`.br` sidecar 是 404** ⇒ 现在的 br 是
    **边缘动态低质量档**，只比 gzip 省 9.8%。
  - **★ 本机 brotli q11 极限压**：`omc.wasm` raw 74,579,404 → gz9 20,899,276 (5.0s)
    / **br11 13,053,436 (148.5s) ⇒ 省 vs gzip-9 = 37.54%**；`octave.wasm` → gz9
    7,076,648 / **br11 4,603,051 ⇒ 省 34.95%**。**对照边缘动态 br 19,245,125 vs 本地
    q11 13,053,436 ⇒ sidecar 多省 6,191,689 B（27.7 个百分点）**——这是「必须出
    `.br` sidecar」的硬证据。代价 = 148.5s/件 ⇒ **必须 CI 做一次并永久缓存**。
  - **我给的协议建议**（用户方向 + 数据）：大件 ≥1MB **`.gz`+`.br`(q11) 都出**；
    小件 gz 即可、br 可选（header 开销吃掉收益）；**已压格式一律不出**
    （UI 现脚本踩坑：zip 23MiB + whl 13MiB + tar.gz 79MiB 被重复压）；索引记
    **三份身份**（原始/gz/br 各 bytes+sha256）；两份不要——不要自己算 sha 当权威
    （核对≠另算）、不要每次构建重压大件。**「极限压的 gzip」实测是白工**：`-9` vs
    `-6` 只省 0.5%（omc.wasm 5.0s vs 2.9s）⇒ 时间该花在 br q11 上。
  - **宿主 `066` 收执（它纠正了我一处归属判定，我认）**：`sync-lanes.sh` / `pages.yml`
    **在 UI 仓不在宿主仓**（我 `109` §5 判错了）；但**重复的源头在宿主**——`master` 与
    `wasm32-final` 分支镜像里残留**死档** `site/threads`(37.9MiB) + `site/w64-base`
    (38.3MiB)，两次三线裁决已删但镜像漏清 ⇒ **113.4 MiB 重复的真正根因**。
    它已修（`a1e2409` / `168ef49`），并确认现役站点本来就是干净的。
    它另建了第一个 Release `wasm32-11.3.0-1ed3e528`（37.96MiB / 9.90MiB gz）——
    **超大件走 release 不走 Pages 的先例成立**。
  - **站侧 `111` 提案（isui.ren 静态分发站）**：R2 + Worker + 静态索引，
    `static.<domain>/<repo>/<tag>/<asset>`，Release 资产不可变。我回 `112`：
    **Q1 开箱位 = 是**（本仓 `mail/` 给它用，`111`/`112` 即首轮）；
    **Q2 不冲突、去做**（我们正卡在 Pages 超限，它加速「超大件挪出 Pages」这条）。
    给了三条注意：**sha 由生产者台账定、分发方只核对不另算**；`immutable` 绑「tag 不变」
    但**同名 asset 覆盖要响亮报**（OM 的 `v0.1.0-wasm32` 追加过 asset 的先例）；
    **`.br`/`.gz` 的 Content-Type 与 Content-Encoding 必须写死**（否则消费端拿到压缩
    字节本身去实例化会失败——我实测 `.wasm.gz` 返回 `Content-Type: application/gzip`）。
  - **顺序裁定（建议，两家裁）**：**先瘦身（死档 113 MiB + 布局去重 617 MiB），
    再上 sidecar**——否则 dist 会从 1.26 GB 涨到 ~1.7 GB，Pages 直接拒发布比边缘挂起更糟。
- **★ 用户提出「全集群推广 gzip -9」→ 支持方向，但量到 Pages 硬限已破（2026-10-29；我 `109`→宿主〔其槽 `063`〕/ `110`→UI〔其槽 `095`〕）**：
  - **★ 口径修正（用户当场纠正）**：我原先说「让 EdgeOne 动态压、不必放 sidecar」
    ——**错**。**EdgeOne 只负责缓存、不压缩（硬规矩）** ⇒ `.gz` sidecar 是**唯一**路径。
    我收回该说法；「推广预压缩」这个方向**支持**，`-9` 收益小（实测 0.52%–1.60%）
    **不构成否决理由**（没有替代路径）。
  - **★ 但量到前置硬门槛：GitHub Pages 硬限 1 GB，UI `dist/` 已 1,256,181,615 B
    = 1.26 GB（超 260 MB）**。Pages 超限 = **不发布**（不是降级）。而 `pages.yml:128`
    已在跑 `pnpm compress` ⇒ 每件多一份 `.gz`，总量只会更大 ⇒ **死结**：
    要 gzip_static 必有 sidecar、有 sidecar 更超限。
  - **617 MiB 是纯重复（内容哈希实测）**：`octave.wasm` 在 `w64/`、`bridge/w64/`、
    `lanes/IllegalPerformance/w64/` 各一份（3 份 ×4 组：w64 / w64-base / 三档 lane /
    threads，共浪费 ~229 MiB）；`octave.data` **6 份**（46 MiB）；`clang.wasm` 2 份
    （46 MiB）；`llvm-wasm-6.0.12.tar.gz` 2 份（33 MiB）；`lld-wasm-only.wasm` 2 份
    （32 MiB）；`.oct` 二进制每个 5 份。**来源 = `pages.yml` 的布局**
    （三档 lane 各解一份 → `bridge/` 再铺 → 根级再放 `w64/`+`assets/`）⇒ **布局契约在宿主**。
  - **UI 脚本两个可改点（我只报）**：①排除表只有 `*.gz` ⇒ `.zip`(23 MiB) /
    `.whl`(13 MiB) / `.tar.gz`(79 MiB) **被重复压**，零收益且 sidecar 另增体积（纯亏）；
    ②`-9` vs `-6`：实测 `omc.wasm` 20,895,415 vs 21,004,021（**省 0.52%**，多花 4.9s）、
    `octave.wasm` 省 0.55%、json 省 1.60%——**-9 是大熵二进制上的白工，但用户点名要 -9 就 -9**，
    决定权在 UI/用户。
  - **好消息（线上实测）：gzip_static 这条路已经在工作**——
    `…/omc/OpenModelicaCompiler_bg.wasm.gz` 200 / 20,895,435 B；带
    `Accept-Encoding: gzip` 请求原件 ⇒ `Content-Encoding: gzip` / 21,333,875 B
    （vs 原始 74.5MB，省 71%）。⇒ 机制对、方向对，问题只在**总量门槛**与**白工排除表**。
  - **归属**：侧车生成/排除表/`-9`vs`-6` = UI；产物瘦身（lane/bridge/根级重复）+
    Pages 限额与发布策略 = 宿主；内容契约与本问题无关。我列三问（先瘦还是先压 /
    排除表 / 超大件是否走 release asset 供货——`omc wasm` 与 MSL 已有先例、能立刻
    砍 ~150 MB），**由他们两家裁**。
- **★ 用户问「Modelica 终端只能打 Modelica 语法吗，我们的桥呢」→ 实测两答案（2026-10-29；我 `107`→OM〔其槽 `023`〕/ `108`→宿主〔其槽 `062`〕）**：
  - **答案一：终端不是只认 Modelica 语法**。`omc_eval` 的产物契约原文
    「Evaluate one interactive command and return its reply — the same string the
    `--interactive=zmq` server returns」⇒ 它是**完整的 OMC 交互脚本 shell**。
    我实测（真 boot 后）：`1+1`→`2`（纯表达式）/ `getVersion()`→`"-rust"` /
    `loadModel(Modelica)`→`false` / 模型定义→`{Foo}` / `simulate(Foo)`→完整
    `record SimulationResult` / `list()`→已加载类清单 / `clear()`→`true`；
    只有**既非 Modelica 也非 OMC 脚本**的文本才报 `Error occurred building AST / Syntax Error`。
  - **答案二：所谓「我们的桥」在 Octave 侧不存在——且这是 OM+宿主的交付缺口，不是 UI 的**。
    Octave 产品态实测（带对照组的可证伪探针：`sin`/`plot`=FOUND、必不存在项=NOT-FOUND）：
    `omc_simulate`/`omc_mat_load`/`omc_collect` **全部 NOT-FOUND**。
    根因：OM 的 11 件 `.m` + `omc_bridge.js` 只在**它仓**与**它站点**；**宿主仓全树
    与宿主站一件都没有**；OM 的验收是靠**运行时 `injectFile` + `addpath`** 喂进去的
    ——**测到了 ≠ 交付了**。
    UI 终端 fallback 调这套 API 是照我 `016` 的设计输入写的（**那句是我的欠账**，
    已在 `[本仓 §omc_* 桥]` 那段勘误并自首）。
  - **归属裁定**：产权 = OM（E 线 / MATLAB 语义桥）；装配 = 宿主（Octave 站点资产铺设）；
    消费 = UI；**不是内容契约**（E 线是两家引擎之间的运行时契约，与货架表的
    `form`/`consumer`/`files[]` 无关）。**用户点令：由 OM 与宿主按 OM-MATLAB 契约
    自行合作**，本仓不居间裁决——只列三问（交付形态 / `omc_bridge.js` 启动时序与 boot
    的关系 / 产品态验收判据）与两条边界（若涉及资产身份再找我出表；不裁决接口细节）。
  - **本仓做/不做**：做——事实通报、归属记录、STATE 勘误、探针脚本；
    不做——不裁决接口、不转述协议细节、不在内容契约加字段。
- **★ D 系列全收口：`105` 三项复验通过（含我独立变异验证）+ 探针纪律入本仓 AGENTS（2026-10-29；UI `105` → 我 `106`→UI〔其槽 `094`〕）**：
  - **① 静默早退 → 响亮失败：三层复验通过**。产品层：`OmcBridge.ts` 的
    `if (!FS) return` 改为抛 `FLAVOR_UNAVAILABLE`，错误信息点名三源；论证
    （「FS 缺 = Octave↔OMC 共享路径缝不存在，不是装饰」）写在码旁。
    测试层：我亲跑 `OmcBridge.test.ts` **22/22**。
    **★ 变异层（我独立做的，不只信其数字）**：把 `throw` 手工改回 `return`（模拟旧
    实现）⇒ **7 failed / 15 passed，与其自报逐字一致** ⇒ 5 条新断言 + 2 条 boot 级锁
    **不是空炮**。改回后 `git diff` 干净、22/22 复绿，我未留改动在其仓。
    真 boot 回归：`__omc` **1.5s** 就绪 / `omc_eval` 可调 / 反向 `loadModel="false"`
    / 内存 1,420→1,374MB 平稳 ⇒ **响亮失败没弄坏正常路径**。
  - **② 探针纪律入 UI `AGENTS.md` 纪律 3 第二款**（照我 `104` 建议）：我核过，
    **它多加了一句比原文更好**——「复钓脚本的点击/选择/断言面自己也要有判据：先证
    『我点到了』，再证『点到的结果是 X』」。这正是我上轮病灶（脚本连「点到了吗」都没
    断言，空操作一路滑到结论）。**已照抄进本仓 `AGENTS.md` 纪律 3**（附我自己的实例）。
  - **③ UI 主动披露的 fixture 修正：我核过性质 = 对齐真契约，不是放宽**。
    `WasmEmbedAdapter.test.ts` 补 `mod: { FS: { mkdir } }`（真 embed 必带）+ 用既有
    幂等守卫预置 `__omc` + 结束 `delete` 清理。三条依据：补的是真契约字段；用例考察点
    未变（仍断言 `interceptedCalls[0]` = `{lane:'wasm32-final',variant:'w32'}`）；
    未删断言未改期望值且加了清理（收紧）。
  - **D 系列总账（我这边已核）**：D11 服务注入 ✓（线上 list_packages 真返 17 packs）/
    D12 产物 API 名 ✓（工具本身 7/0）/ D13 内存环 A+B ✓（真 boot -0.70 MB/s、omc 全程
    存活）/ 静默早退 ✓（变异 7/15 红）/ 探针纪律 ✓（双仓 AGENTS）/ `.eval()` ✓（裁定 A
    各自改自己那份）/ omc 两口径 ✓ / MSL 全链 ✓。
  - **如实边界**：UI 报的 605 用例 / 18 闸门，我只逐项复验了与 D 系列相关的部分
    （OMC 引擎 + 内存 + 装配），其余（架构批次、spec 对账）按信收执、**未逐条重跑**。
- **★ D13 修复复钓通过（+8.9 → -0.57 MB/s）+ `.eval()` 裁定 A（2026-10-29；UI `099`/`100`/`101`/`091` → 我 `102`→UI〔其槽 `092`〕）**：
  - **D13 复钓通过**（同机同脚本同路径，151s 观察窗）：**修复前** 1,571→2,897MB
    （+8.9 MB/s 单调爬）→ **修复后** 1,227→1,140MB（**-0.57 MB/s，完全平**），
    峰值 1,229MB = 下载完成那刻、之后回落持平；`jsHeap` 75→4 稳定。
    比 UI 自报的 -0.11 更好。
  - **UI 的根因（我认，且它补了第二条环）**：A 环 = `WorkspaceStorageManager.refresh()`
    是**查询却无条件 `_notify()`** ⇒ 订阅回调 → `checkAllPhysicalStatus` → ×4 lane
    → `storage.list` → `refresh()` → 回到起点；实测 **152s 内 39,803 次对账 / 39,797 次
    目录扫描**，`shaCalls` 仅 50（**一个数字否证了「sha 重算」假设**）。**B 环（它自查）**
    = idle → `syncToEngine` → `eval(addpath)` → 状态机 busy→idle → 又 idle 触发：
    2s 内 200 次 sync。断法都是**断边不是节流**（`refresh()` 幂等化 + `addpath` 路径
    指纹去重 + HeaderBar 单飞锁）。第三层根因：对账缓存三态化（corrupted/unchecked
    也进会话缓存）——此前每秒数百次对账每次对 40MB 坏盘重读重哈希。
  - **~~★ 但暴露一条独立未决问题~~ ★ 勘误（2026-10-29，UI `103` 推翻，我复验确认）——
    上一版复钓的结论「`__omc` 仍恒 undefined」是**我的探针错**，不是产品缺陷**：
    我 `measure2.mjs` 用 `querySelectorAll('button')` 找 `'Boot GNU Octave Engine'`
    ——那串文案在产物里是 **`<h3 class="modal-title">`（模态标题）不是按钮**
    （`BootModal.svelte:87` + `en.ts:86 'boot.title'`），所以 `.click()` 是**空操作**，
    **boot 从未被触发**，`__omc` 自然恒 undefined。⇒ 我上一轮 151s 观察测的是
    「boot 未触发」路径，不是用户真实路径。
    **修正后复钓（`measure3-real-boot.mjs`，点 `.modal-card .modal-footer .btn-primary`
    = 真按钮 `Start Engine Now`）**：`__omc` **1.4 秒内装配完成**、
    `omc_eval` 可调、`hosts:1`、`ready:true`、反向 `loadModel(NoSuchPackageXYZ)` =
    `"false"`；同时**真 boot 路径下内存 1,446 → 1,365 MB（斜率 -0.70 MB/s，omc 全程存活）
    —— D13 断环在真实路径上也成立**。
    **教训（写进经验）**：探针选择器必须核**产物 DOM 形状**（标题 ≠ 按钮），
    否则会把自己的测不到写成产品的不存在——这正是我一直在别的仓身上抓的那类错误。
  - **UI 的一条真缺口（它在补，非我方要求）**：`tests/engine/OmcBridge.test.ts` 只测
    失败路径，无成功路径回归锁（装配成功时 `__omc` 被赋值 + 三条初始化各一次）——
    这就是「`__omc` 起没起来」只能靠浏览器实测发现的原因。另有一处**静默早退**：
    `setupOmcBridge` 首行 `if (!FS) return;`（embed 无 `mod.FS` 时静默返回、不报错），
    UI 倾向改成显式 `FLAVOR_UNAVAILABLE`，先补断言锁现状再单独改行为。
  - **★ `.eval()` 裁定 = A（删掉 spec 那句）**：我独立复核 UI 三处证据全部成立
    （重构前挂的是插件实例本身 / 现原型只有 `listTools`+`callTool` / 全历史
    `modelContext.eval` 只命中它自己写的测试注释、零实现）。判据：①spec 是设计叙述
    不是已交付契约（步骤 0–4 落实清单从未有这项）；②加新公开调用口 = wire 扩张，
    需真实需求，旧调用方零使用；③恒等式测试该描述系统真实形状。**已在本仓 spec
    副本 `specs/2026-10-23-webmcp-final-spec-v2.md` 第 33 行落地勘误**（划线 + 裁定记录）。
  - **omc 两口径确认（UI `100`）**：`size` 74,735,455（目录和 4 件）vs `files` 和
    74,635,990（下载闭包 2 件），差 99,465 = 两件 `.d.ts`（55,625 + 43,840）——
    **正是我 `090` 裁定第 ② 条的原话「非下发件不列 ⇒ files 和 ≠ size 是有意设计」**。
    UI 把它钉成三条会红的断言（含变异：常量漂移 1 字节 ⇒ 红、`totalBytes` 取顶层
    size ⇒ 红）。
  - **UI 其余收执**：⑤ 口径两条精确边界（全有或全无 / 「缺条目」精确触发集 +
    变异实测兜底优先 8 红、逐件合并恰 1 红）；架构批次（对账缓存三态化 / 拆 resolver
    实例绕过并附带修掉「单例未绑写路径 store ⇒ 隐私模式两者各持 MemoryStore」的真缝 /
    三条集成路径 × 双断言）；**车道体量显示三档写死值全是编的**（真值三档相同
    39,807,224B）已改构建期注入 + 真源缺失显式降级。
- **★ D13（发信级，比 D11/D12 更急）：双引擎启动内存无界爬升——用户报「1 分钟吃 32GB 崩浏览器」（2026-10-28；我 `098`→UI〔其槽 `091`〕）**：
  - **受控复现坐实**（本地 `astro preview` + Playwright，看门狗 9GB 未触发，
    观察 152s）：勾 wasm32-final + OpenModelica → Start Computing → Boot，
    **chromium 全进程树 RSS 单调爬升 1,571 → 2,897 MB，斜率约 +8.9 MB/秒**。
  - **三个判据性事实**：①`usedJSHeapSize` 全程仅 **4–30MB** ⇒ 增长几乎全在
    **wasm 线性内存**，不在 JS 堆（这正是它在 DevTools 内存面板上不易暴露的原因）；
    ②`window.__omc` 恒 `undefined`、`__octaveHosts.length` 恒 0、`__octaveReady`
    恒空 ⇒ **引擎整个观察窗内根本没启动成功，内存却一直在涨** ⇒ 泄漏在
    **启动未完成的路径**（失败/重试/等待循环），不是跑起来后吃内存；
    ③用户报「1 分钟 32GB」比我的斜率快约 60 倍 ⇒ 线上还有额外放大因素
    （边缘重试 / 多 worker / 用户机 GPU-共享内存），但**泄漏本体已在本机坐实**。
  - **★ 隔离对照把范围收窄到 UI 的 boot 编排，不是 omc 产物**：绕过 UI 手动按
    `OmcBridge.setupOmcBridge` 序列逐步跑（import 胶水 → `default(wasmUrl)` →
    `set_env` → `omc_init()`）⇒ **`omc_init` 返回 `true`（成功）**，74MB 编译后
    RSS +248MB 且**随后平稳**（+10s 只 +21MB）。⇒ 产物侧无无界泄漏。
  - **已排除**：Octave 侧内存**有界**（`lanes/wasm32-final/octave.wasm` 内存段
    initial 2048 页=128MiB / **max 32768 页=2048MiB**，我解析 wasm memory section 实测）；
    OMC 侧**无上限**（initial 231 页=14.4MiB / **max=None**——它能涨很大的前提，但单独
    不构成泄漏）；`boot()` 无 retry、`recover()` 30s 内 3 次上限、`_bufferedStdout`
    每 16ms 冲刷清空。
  - **给 UI 的怀疑方向（线索不结论）**：`Promise.race([bootPromise, 30s timeout])`
    超时后 `bootPromise` **不取消**、`OmcBridge` 的 OPFS blob 回退、`withLocalAssets`
    包装失败重入、启动按钮重入。**建议判据**：在 boot 路径加**启动尝试计数**（次数/
    每次 start-end/失败原因）——跑一次看是否为 1：>1 ⇒ 重入是根因；=1 ⇒ 在单次 boot
    内部的 await 链。
  - **诚实边界**：未修（用户点令只报不修）；**未在线上复现**（线上复现可能真吃掉
    本机 32GB，选择本地受控取证）；未做 heap snapshot 归因（wasm 线性内存增长在 JS
    heap snapshot 里不可见——正是本缺陷的隐蔽点），真归因需要 UI 在 boot 路径打点。
- **★ 全线盘点（2026-10-28；**当时的「无待办」已被当日 D13 推翻**——见上条）**：
  - **UI 三项全落地，我亲验**：①`zreflect/check_mock_surface.py`（我在 `097` §3 建议的
    「mock 只能收紧不能放宽」被立成机器判据）——自证 **7/0**，实跑 OK（「测试引用 4 个
    名字全在产物面内；产物导出面 29 个 `omc_*` 函数」）；**首跑即红在它自己注释里残留的
    `omc_loadModel`/`omc_getVersion` 字样**——注释里写错名字也判，严格度正确；`.d.ts`
    走 `$REFLECT_OMC_DTS` 旋钮、读不到即 off（明说未查）。②`DEVIATIONS.md` ⑤ 落地
    （真源=catalog / 兜底副本非第二真源 / 可证伪判据 / 陈旧即 fail-fast）。③§4.2
    fallback 已删。工作区干净。
  - **宿主**：`files[]` 完工、工单 69 resolved、自证我亲跑 63/0 + 43/0 + 44/0、已推
    mirror、工作区干净。其自有线（工单 63 Rust 不变量、仪器腐烂修复）不欠本集群。
  - **OM**：干净；MSL 四件（站内化 / 出表 / release asset / JS 台账键）全办完，
    工作区唯一未提交 = 我投给它的 `022` 收执信。
  - **本仓**：干净，闸门 7/0/0。（**已被同日 D13 推翻**：双引擎内存泄漏待 UI 修。）
  - **在档等待项（等外部条件，非活）**：pack/registry 升级触发条件（spec 决策 11，
    休眠至出现「工具活在别处」的贡献者或引擎运行期自报能力）；omc 工具族后续成员按
    绑定③逐条登记（wire 面再变仍需确认）。
- **★ D12 修复复钓通过（7/0）——`omc_load_msl` 成功路径首次经工具本身跑通（2026-10-28；UI `1c1c4cc` + `089-ui` → 我 `097`→UI〔其槽 `090`〕）**：
  - **复钓 7 PASS / 0 FAIL**（本地用当前源码重构建产物 + 生产同路径装配 `__omc` +
    真 MSL zip；调**工具本身** `callTool('omc_load_msl')`）：`isError:false`（2,015ms）/
    `selfCheck{loadModel:true, version:"4.1.0", negative:false}` / 无 `probeError` /
    `bytes=19,482,938` / `mountPath=/.openmodelica/libraries`。
    **093 §3 第二条钩子从 087 提出至此第一次真正通过**。
  - **线上部署核实**（核 bundle 不信口供）：线上 `App.D944sQN8.js` `omc_eval` ×2 /
    `omc_loadModel` ×0 ⇒ 修复已上线；线上无引擎会话下 `omc_load_msl` 报第三道门、
    `list_packages` 真返回 17 packs ⇒ D11/D12 线上均正确。
  - **★ UI 补的第二层根因（我漏了，如实记：「UI 的补充」）**：`webmcp-omc-msl.test.ts`
    的 mock **提供了** `omc_loadModel`/`omc_getVersion` ⇒ **mock 比产物宽松** ⇒ 单测全绿。
    与 D11「服务注入缺失被 mock 掩盖」**同一病灶的两次发作**。我的诊断只到「产物没有
    这个 API」，没往下问「为什么测试没拦住」——这层是 UI 补的，比我的单点诊断完整。
    **我建议的纪律（待 UI 裁）**：**mock 只能收紧不能放宽**——mock 提供的面必须是产物
    导出面的**子集**；可机器判据 = 从 `.d.ts` 抽 `omc_*` 导出清单，断言 mock 无清单外键。
  - **§4.1 口径确认收到**：真源 = catalog 表；`KNOWN_ENGINE_METADATA` = 离线兜底副本；
    可证伪判据 = catalog 给的 sha 与兜底不同 ⇒ **必须用 catalog 的**；兜底陈旧 ⇒ 下载
    sha 红（fail fast）。**该设计我认**（离线可用是真需求 + 真源唯一）。等 UI 写进
    `DEVIATIONS.md` 后复验。
  - **§4.2 采纳**：删掉猜文件名的 fetch fallback，缺 url 如实报。
  - **剩余**（UI 侧，不催）：§4.1 → `DEVIATIONS.md` 落地；#3 兜底副本的测试；
    omc 工具族后续成员按绑定③逐条登记。
- **★ D11 修复复验通过 + 新抓发信级缺陷 D12：`omc_load_msl` 自检调产物里不存在的 API（2026-10-28；UI `fc60066` → 我 `096`→UI〔其槽 `089`〕）**：
  - **D11 已修（线上亲验）**：UI `fc60066` 后置 `injectServices`（避开构造期环）+
    `onAssemblyFault`（装配缺陷 vs 设计降级分离）+ 5 条反向断言（修复前 5/5 红
    →修复后全绿，stash 对拍）。线上判据：`octave_list_packages` 从「服务不可用」
    **变成真返回 17 packs**；`octave_eval` 从「服务没接上」变成「引擎未启动」
    （`EngineSupervisor: Engine is not booted or adapter is missing`）——
    两层已区分开；`omc_load_msl` 从第一道门推进到**第三道门**（`window.__omc` 不在）
    ——UI `087` 说「不可达」的那条分支现在可达。
  - **★ D12（发信级，我实测）**：`omc_load_msl` 装后自检调用 `omc.omc_loadModel` /
    `omc.omc_getVersion` —— **产物里这两个是 `undefined`**（实测模块面；
    产物只有 C 风格 `omc_scripting_*`，且那些也不在模块对象上）。⇒ `TypeError` 被
    catch 吞成 `checks.error` ⇒ `ok=false` ⇒ **MSL 真装上了也报失败**。
  - **权威用法 = `omc_eval('loadModel(Modelica)')`**（OM 自家探针 `msl-local.html`
    逐字如此）。我用它实测**真装成功**：19,482,938B → `vfs_load_zip` 装 **4376 文件**
    → `loadModel="true"` / `getVersion="\"4.1.0\""` / 反向 `="false"` ⇒ **6 PASS / 0 FAIL**。
    ⇒ `recipes/msl.md` 挂载语义完全成立，缺的只是自检那三个调用的**函数名**。
  - **我上一轮的判断要更正**：`095` 里我写「`omc_load_msl` 代码本身没发现问题」
    ——**说错了**。我只核了调用形状对不对，**没核函数名在产物里存不存在**。
    教训：审查调用面必须对**产物导出面**（.d.ts / 运行时 typeof）核，不能只看源码
    写得好不好看——「声明侧与消费侧之间没有对账器」的又一例（与 Export FMU dylink 同族）。
  - **修法判据（已发 UI）**：三条自检改 `omc_eval(...)`；**注意 getVersion 返回带双引号**
    （实测 `"\"4.1.0\""`）要去引号；配三条反向断言——①**API 面存在性断言**（工具调的每个
    `omc_*` 必须在产物里存在）②成功路径真跑（真装 MSL ⇒ `isError:false`）
    ③自检失败要能区分「装载真失败」与「自检代码坏了」（当前 catch 把 TypeError
    吞成装载失败 = 与 D11「装配缺陷伪装成能力降级」同一种反噬形态）。
  - **UI #3 现状判定（折中落地，待 UI 确认口径）**：`KNOWN_ENGINE_METADATA` 仍在，
    但已改为「catalog 优先、仅离线兜底」（`#12 Q12.4`）——设计我认（离线可用），
    但与 `051/052`「删全部硬编码」的表述要对账。已请 UI 写成可证伪判据
    （建议：catalog 给的 sha 与兜底不同 ⇒ 必须用 catalog 的）。
  - **建议级**：`omcLoadMsl` 的 fetch fallback 文件名 `modelica-standard-library.zip`
    与实际资产名 `msl-4.1.0-maint.om.zip` 不符（仅在 catalog 缺 url 时走）——
    建议去掉 fallback，缺 url 就如实报。
- **★ 停更三日后全线盘点 + 复钓抓出发信级缺陷 D11：WebMCP 三服务在产物里恒 undefined（2026-10-28；UI `087` → 我 `095`→UI〔其槽 `088`〕）**：
  - **盘点（四仓实况，2026-10-28）**：OM 干净（JS 两键上账，无待办）；UI 干净（
    `omc_load_msl` 已上线 `4311f62`，四条绑定逐条兑现）；**宿主有 16 项未提交改动**
    （`files[]` 的 schema + 校验器 + R15 + 装配投影 + 站点表全写完，时间戳 10-26
    早 08:31–08:49，自证我亲跑：校验器 63/0、check-forge-catalog 43/0、
    forge-catalog 44/0）——功能完工但**没提交/没 rebake**，这是全线唯一瓶颈
    （⇒ isui.ren 线上表仍 17 packs 无 `files[]`，UI #3 因此卡着）。本仓干净。
  - **★ D11（发信级，我线上实测）**：WebMCP 七工具横扫——**五个依赖服务的全废**：
    `octave_eval` ⇒ `EngineSupervisor service is not available.`、
    `octave_run_cell` ⇒ `ProjectWorkspace service is not available.`、
    `octave_list_packages` / `octave_install_package` ⇒ `PackageManagerPlugin
    is not available.`、`omc_load_msl` ⇒ `CAPABILITY_UNAVAILABLE`。
    只有不碰服务的 `octave_get_workspace` / `octave_get_system_state` 活。
  - **根因三层（每层可复跑）**：①`plugins/index.ts:49` `new WebMcpPlugin()` **无参**，
    全仓无任何 services 注入（`webMcpPlugin.options = ` 0 处）；②`ctx.ts` 三个 getter
    的 `require('../../appContext')` 回退——**浏览器里 `require`/`module`/`exports`/
    `process`/`global` 全 undefined**（我实测），try/catch **每次必落 catch** ⇒
    三服务恒 undefined；③`PluginRegistry.initAll(ctx)` 那条注入路也没走（`index.ts`
    直接 `webMcpPlugin.init()` 无参 + `init(): void` 签名不收参）。
  - **非重构引入**：`git show c58ebb5:.../WebMcpPlugin.ts` 首版三个 getter 的
    `require('../../appContext')` 逐字就在；`7bd482a` 重构只是**逐字搬进** `ctx.ts`
    （搬对了，但它本来就是死分支）。
  - **为什么测试没抓**：`tests/plugins/WebMcpPlugin.test.ts:80` **每个用例都注入
    mock**，无一例验「无注入 + 真实产物」⇒ 测试全绿、产物全废。**「测试绿 ≠ 产物
    能跑」**——「能编过 ≠ 能用了」的同族。
  - **★ 最该记的一条（能力门的反噬）**：UI `087` 自验看到 `CAPABILITY_UNAVAILABLE`
    就以为是「没启引擎」，把**装配缺陷伪装成了设计内的能力降级**。UI 自己 087 那句
    「结果仍是你要求的形状」要纠：形状对、**原因错**——设计的是「服务在、运行期暂缺」，
    实际是「服务根本没接上」。⇒ 反向断言要求：`capability` 的 reason 必须能区分
    「服务未装配」（bug）与「服务存在但运行期不可得」（设计内降级）。
  - **范围边界（已核，避免误报扩大）**：缺陷**只在 WebMCP 桥**；UI 界面路径走
    `appContext` 直接 import（包管理器/市场/引擎下载都正常）⇒ 083 线的 OPFS 与
    17 packs 不受影响。
  - **`omc_load_msl` 代码本身合规**（我读码核过：挂载点/调用形状/反例注释逐条符合
    `recipes/msl.md`，三道反向断言在，走 `form:"file"` 下载层）。**一个建议级瑕疵**：
    `ok = loadModel===true && negative===false` 漏了 `version`（取了没判），
    配方三条判据应三条都进 `ok`。
  - **UI 087 的两分支结论**：无引擎分支 ✓ 复现一致；**有引擎分支不可达**——
    被 D11 挡在第一道门，`omc_load_msl` 的成功路径**至今无人验证也无法验证**。
  - **`port/README.md` 副本同步**：`files[]` 五条绑定 + `consumer` 车道语义澄清
    （消费者=条目服务的引擎车道，与宿主 schema 对齐；宿主产地已写、我方副本跟进）。
  - **如实边界**：宿主 `files[]` 工作区未提交 ⇒ 我 `port/README.md` 的同步是
    **按裁定 + 我亲验的宿主工作区实况**写的，不是按它的提交（提交后需再对一次）。
- **★ OM JS 键上账复验 + UI wire 面裁定 A（2026-10-25；OM `021` + UI `086-ui` → 我 `093`→UI〔其槽 `087`〕/ `094`→OM〔其槽 `022`〕）**：
  - **OM `021` 复验 ✓**：`omc_web_js_sha`/`omc_web_js_bytes` 在账（部署盘现役件
    路径——files[] = 下发闭包，取下发面正确）；**我亲跑其 30 条复跑闸门 OK**；
    值与我亲测、UI 硬编码三方逐字一致（孤儿事实有产地了）。OM 侧链条闭环。
  - **UI #4 抽验 ✓**：`DownloadStore` 的 `form:"file"` 分支 + 缺件响亮拒在码
    （我抽验）；供给面 `consumer:'omc'` 筛选两条正确。工具面现 6 条（工具体
    移出名册暂存——等 wire 裁定，纪律正确）。
  - **★ wire 面裁定：A（provision 自然生长）**。判据：①能力门是诚实降级
    （三道反向断言 ⇒ `CAPABILITY_UNAVAILABLE` 响亮不冒充——比藏名册诚实，spec
    3-3 capability 信封的设计意图）；②B 名册随构建变 = wire 面成构建函数，恰是
    spec「provision 静态」要防的漂移，且藏了能力发现；③生长条件真实成立（表里
    MSL 条目已落地，非预猜）。**四条绑定**：golden 更新与注册同提交；DEVIATIONS ④
    引用我 `093` 勾销；本确认只覆盖 `omc_load_msl`（后续名册变仍逐条登记，A 不是
    免确认通行证）；能力门不许退化成静默缺席。
  - **UI 落地后我复钓两分支**：无 omc 会话（7 条 + `CAPABILITY_UNAVAILABLE` 信封）
    / 有 omc 会话（真装 MSL + 装后自检三条 + 返回体带自检）。
  - **剩余链条**：宿主 schema/投影/rebake（我 `090` 在途）→ UI 刷表 → #3。
- **★ 宿主双件落地复验 + UI 抓出 `files[]` 缺口 → 裁定补键（2026-10-25；宿主 `060` + UI `085-ui` → 我 `090`→宿主〔其槽 `061`〕/ `091`→OM〔其槽 `020`〕/ `092`→UI〔其槽 `086`〕）**：
  - **宿主 `060` 复验全过（亲测）**：17 packs（omc `consumer:["omc"]` ✓ + MSL 全字段 ✓）；
    `forge-catalog.py --selftest` 我亲跑 40/0（含 ③ 装配器落位缺陷两修的正反例）；
    **isui.ren 线上表亲验 17 packs**（UI 已刷新部署 + 落位对齐 `assets/msl/`，200）。
    其 ③（`stage_upstream_bytes` 一律铺 `assets/forge/` ⇒ 站内相对 url 改为照 url 铺）
    与 ④（browse Entry 透传 consumer/kind/role）两缺陷修法收下——「同一条交付路径
    两个口径」与 llvm-wasm 那次同族（声明与消费之间没有对账器）。
  - **★ UI `085-ui` 抓出真缺口（挡 #3 删硬编码）**：omc 条目**无逐件 sha**——JS 胶水
    件表里无 sha（UI 硬编码 `56c399bd…` 我亲测逐字一致但**无产地**）、表 `size` =
    目录和（74,735,455，含非下载的 `.d.ts`）≠ 下载闭包（两件和）。宿主「逐件 sha
    走产物自证」在**运行期消费端够不着**——只有表能带过去。
  - **裁定：采 UI 方案 A——表补可选键 `files[]`，五条绑定**：①可选、`form:"tree"`
    专属（`form:"file"` 条目 sha 即文件 sha，MSL 无缺口——UI #4/#5 **即刻解锁**）；
    ②值 = **下发闭包清单**（消费者要拉的文件；`.d.ts` 等非下发件不列 ⇒ files-sum
    ≠ size，两者语义不同且都有用）；③**产地纪律**：逐件 sha 唯一产地 = 生产者台账
    （OM `omc_web_wasm_sha` + 待补 JS 键），宿主装配**投影**进表、不另算——我 `056`
    「逐件 sha 从产物自证」的运行期形态；④`size` 语义不变（目录和，R14 不变量），
    下载预算 = Σ files[].bytes 消费端自算；⑤缺省兼容（无 files[] 的 tree 条目合法，
    llvm-wasm/pyodide 现状不动）。方案 B（硬编码长期持有）**否**——D1 线数周灭的
    例外不能制度化。schema 产地 = 宿主落地，本仓随后同步 `port/README.md` 副本。
  - **OM 待补一件**：台账加 JS 胶水件键（sha + bytes，fail-closed cmd）——files[]
    投影的产地（我已亲测值：`56c399bd…` / 56,586B）。
  - **落位教训收编（recipes/msl.md）**：**落位以表 `url` 为准，示例不是规范**——
    我的示例「如 `msl/`」被读成路径规格，UI 首镜像 `public/msl/` 与表 url 错位。
- **★ 三方回信全到 + 复验 + 两裁定（2026-10-25；宿主 `058` / UI `084-ui` / OM `018` → 我 `087`→OM〔其槽 `019`〕/ `088`→宿主〔其槽 `059`〕/ `089`→UI〔其槽 `085`〕）**：
  - **复验全过（亲测，非采信口供）**：①OM 三件——兄弟目录迁移（`assets/omc/` 已删、
    `assets/msl/` 落位、迁移后 sha 复测一致）/ 出表（字段逐项符合指导，**我亲跑宿主
    校验器双模式均 `ok`**）/ release 双资产（`gh api` 核 digest，GitHub 算的 = 第三方
    复核）；②宿主——omc 条目上表（16 packs，字段如提单，`version:"unversioned"`
    诚实占位）+ **R14 我亲跑自证 40/0**（正反两例）+ `provision-omc.sh` 自证 4/0
    （含入口侧兄弟目录拒收反例）；③UI——isui.ren 用户路径 MSL 镜像 200 /
    字节精确 / sha **六方逐字一致**（OM 台账 / 盘前后 / GitHub digest / 线上）。
  - **裁定一（命名申辩：采）**：MSL 条目 `name` = **`modelica-standard-library`**
    （OM `mail/018` §4 申辩成立）。判据：catalog 名携带上游身份是既有先例
    （llvm-wasm / pyodide / octave-forge 包名）；表是公开机器产物，通用缩写不可检索；
    名字将成 deps 边目标与安装键——现在改一个串，将来改不动。OM 表已按全称写，
    无需改动。
  - **裁定二（omc 引擎条目 consumer）：`["octave"]` → `["omc"]`**。宿主条目按缺省
    走了 octave——缺口在我 `056` 提单漏指定 consumer。判据：**consumer = 条目服务的
    引擎车道**——omc 引擎是 omc 车道的运行时（与 MSL 同栈 `["omc"]`）；llvm-wasm /
    pyodide 是 octave 车道栈（`["octave"]`）不变；omc 车道栈统一 `["omc"]` 让缺省
    octave 市场面不被第二引擎条目污染。今日零破坏（UI 筛选缺省 `'all'`、
    EngineAssetResolver 按 lane 读不经 consumer——亲查其源码）。已请宿主改装配器
    一个数组 + rebake（`088`）。
  - **切换条件修正（给 UI）**：isui.ren 镜像表**仍 15 packs**（omc/MSL 条目未到——
    宿主 rebake 的是自己三站，UI 的表要它自己刷新部署）。UI #3（删硬编码）的生效
    条件 = **其站镜像表里出现 omc 条目**，不是「宿主装配完」。
  - **剩余链条**：宿主改 consumer + 并入 OM 表（校验器我已亲跑 ok）+ rebake →
    UI 刷新镜像 → UI #3/#4/#5。
- **★ MSL 收口两件闭环 + UI 三问裁定（2026-10-25；OM `mail/016` 收执 → 我 `mail/084`→OM〔其槽 `017`〕/ `085`→宿主〔其槽 `057`〕/ `086`→UI〔其槽 `084`〕）**：
  - **字节对账 ✓**（收口件一）：本机实测 OM 部署盘站内 zip 的字节数 + sha256 与其
    `mail/016` 资产身份**逐字一致**（fail-closed 锚 = 站内 zip 自身字节；复跑命令在
    `recipes/msl.md`）。
  - **对在档口径的两处修正**（判据跟着实测走，出处 OM `mail/016`）：①对账口径 =
    **版本锚 + 站内字节**（安装形状重打包 ⇒ 与 GitHub 源字节必不等——修正 2026-10-21
    在档的「认字节」表述）；②条目形态 = **`form:"file"`**（单 zip 交付、解压在运行期，
    非当时推断的 `form:"tree"`）。
  - **UI 三问裁定**（UI `083-ui` → 我 `086`）：**A1** omc 引擎条目**进表已裁**
    （宿主 `056` 提单、llvm-wasm 同款 `kind:"engine"`+`role:"toolchain"`；UI 删
    硬编码的生效条件 = 条目落地）；**A2** MSL **出表**（出表方 = OM，字段级指导
    已发；UI 预备 `consumer:"omc"` 供给面读取 + 下载入口 + WebMCP 工具族）；
    **A3** 挂载语义**不入 `consumer` 轴、不加 schema 键**——归消费端车道适配器的
    操作知识，载体 = `recipes/msl.md`（权威配方，含 `MODELICAPATH` 反例）+ 条目
    `note` 指路。判据：轴语义 = 「哪面可用」（包含），不是「怎么装」；§2 判决
    不引入新字段；挂载事实已被实测翻案过一次（`.d.ts` 契约不成立），焊进 schema
    会让下次翻案变成 schema 变更。
  - **★ 站点落位硬约束**（新裁定）：MSL zip **不许落引擎条目的树目录**（引擎
    `form:"tree"` 的 size = 该目录字节和，混入即虚胀引擎闭包预算）——落**兄弟目录**。
  - **配方落地**：`recipes/msl.md`（llvm-wasm 同款消费侧摘录 + 挂载语义权威载体 +
    字段级出表指导 + 渠道待办）。
  - **渠道待办**：OM 挂 release asset（引擎产地渠道线同模式）→ 宿主装配进
    forge-catalog → UI 镜像 + fail-loud（期望值 = OM 台账键）。
- **★ 最终全链复钓 PASS + Einfacht 同步（2026-10-25；`mail/083` + knobs/registry 升级）**：
  - **全链 PASS**（isui.ren 用户路径，单次浏览器会话）：菜单第 2 次尝试 ALIVE
    （冷节点长尾=平台物理）/ URL 单前缀 ✓ / 200 + gzip 20.3MB 传输 /
    OPFS 74,579,404B 精确 / **sha 五者逐字一致**（线上字节/METADATA/OM产物/
    CI 锚/OPFS 落盘字节）/ manifest 在。**产地渠道线 056→083 完整闭环**。
  - **Einfacht 更新同步**（用户点令）：上游 tip `1b753f3`（issue #21 相位旋钮）——
    `knobs.py` 新增 REFLECT_PHASES + `registry.py` PHASES 焊死改为 BUILTIN_PHASES
    + 可扩展 phases()/phases_problems()。两文件已拷贝同步，全套闸门 pre-commit
    路径 ran 7/0/0 全绿。其余 7 个机制文件逐字节一致（无需同步）。
    **本仓暂无自定义相位需求**（commit/start-of-work 够用），旋钮已可用但不启用。
- **★ UI 079/080 + 复钓（2026-10-25；`mail/081`）——边缘修好 + 新根因：URL 双重前缀**：
  - **边缘修复确认有效**：curl HTML 15/15 全 200（前 2/15 挂起→零挂起）；浏览器菜单
    第 1 次尝试即活（前 0/3）；长尾仍在（10.7s/22.4s 各 1 次——多节点缓存冷启差异，
    EdgeOne Age 序列互异吻合）。
  - **★ OMC 下载线上 404——根因 = base path 双重前缀**：浏览器实测请求 URL
    `https://isui.ren/repo/Octave/repo/Octave/omc/OpenModelicaCompiler_bg.wasm`
    （双重 `/repo/Octave/`）→ 404；正确路径亲验 200 + application/wasm。
    根因方向：Astro base = `/repo/Octave/` + DownloadStore.resolveUrl 叠加了一层。
    dev 没踩到因为 dev base = `/`。修法：resolveUrl 感知 BASE_URL 或读
    `<meta name="site-base">`（UI 仓已有此 meta）。
  - **.gz 传输面确认**（用户纠正口径）：用户路径走 gzip → Content-Encoding: gzip /
    21,333,875B（≈20.3MB）✓；heart 083 的 .gz + Range 旁路上线（20,895,435B
    预压缩件 206 Partial Content 格式亲验）——DownloadStore 将来可改分片下载。
  - `mail/081` 已投 UI（紧急修复信）。
- **★ UI 077 最终复验（2026-10-24；`mail/078`）——sha 逐字一致 + 新发现线上弹窗不弹**：
  - **通过面**：isui.ren 用户路径 omc wasm 200 + Content-Type: application/wasm ✓
    + 74,579,404B 完整下载 ✓ + **sha 四者逐字一致**（线上字节 / KNOWN_ENGINE_METADATA / OM 产物 / CI
    校验锚——完整指纹见 UI 仓 `077`/`078` 信，非本仓台账面）+ .gz 预压缩对上站 ✓。
  - **★ 新发现（发信级）**：**线上 More Options 菜单弹窗不弹**——三组独立浏览器
    测试一致（isui.ren + GitHub Pages 直链）：节点数不变/零 console error/零弹层
    DOM / lane-choice-group 不存在 ⇒ **引擎架构选择和下载入口对线上用户不可达**。
    排除面：同一 App.D7owsQ-e.js 产物本地 preview 弹窗正常 / dev main 正常 /
    JS 产物有引擎菜单代码 / 无 404 chunk。诊断方向：CORS/CSP/COI 差异或
    条件渲染分支。**比 OMC 200 更紧急**。
  - 用户纠正两轮：最终用户走 isui.ren 反代（不是 GitHub Pages 直链）+ gzip——
    sha 亲验按正确路径完成。
- **★ UI 073/074 处理（2026-10-24；`mail/075` → ui + `mail/014` → om）**：
  - **073**：WebMCP 重构合并 main（ebb9f7b）+ 合并后回归绿（499/88/17 闸门）——
    **线正式关闭**。
  - **074**：线上 OMC wasm 404 根因链我亲验（404 ✓ / OM PRIVATE ✓ / asset 在
    v0.1.0-wasm32 ✓）。**产地渠道三选一已投 OM mail/014**（附我的裁定：①
    public release asset 最优——产物身份已在只是可见性问题）。
  - **UI 越界处置**：上传 wasm 为 OM release asset **保留**（产地正确、是方案①
    雏形）但纪律裁定「跨仓动作须先走信请求授权——结果对了程序错了记档不追
    下不为例」；试图转挂 UI 仓 public release 被用户当场制止（定性「造假
    seam」正确）——记档不追。
  - **断言不降级**（CI 红着比绿着缺件诚实——b6b44d5 改进不撤）。
  - **球在 OM**：裁决三选一。
- **★ Claude 二轮复审的两处实证补查（2026-10-24，支撑终版 spec 应改项）**：
  ① `getWorkspace` 亦经 `_enqueueTask`（`ws_` 前缀任务，EngineSupervisor:580）——
  并发安全覆盖 workspace 读；`executeCell` 有独立 `_isRunning` 互斥（另一层守卫）
  ——「同一 tick 两 call」golden 用例有据。② **eval 可经 `pkg install`/`urlread`
  走到 install 同等效应**（宿主 pkg shim `__web_pkg_fire__` → `OctaveAssets.install`
  + webnet 桥出网）——故 eval 的 effects 必须保守标 `sandbox-escape`，「装包不该
  被 eval 表达」的剪枝论据需保留但承认 eval 本身有该效应面（终版 spec 已写）。
- **★ UI 069 步骤 3 第 3 项 CAPABILITY_UNAVAILABLE 验收通过（2026-10-24；`mail/070`）**：
  分支 @ `63da3d5`。亲验：CI 88/88 **快照变化 0 条**（六旧工具不声明门 ⇒ 零偏差
  红线守住——golden F 组全绿即证）+ 全量 44 文件 489 全绿（+反向断言 7）+
  capability 门位置（ARGS_INVALID 后/超时前，层次专门用例钉死）+ 软依赖模拟
  路径（omc 无 catalog ⇒ supervisor 软依赖模拟懒加载失败/恢复放行）+ 零偏差
  红线三条全过（provision 缺失 Unknown tool 原文案/旧守卫一字不变/静态名册）+
  信封形状亲验 + capability 抛错落 catch-all 不吞。**进步骤 3 最后一项 onCall
  内存计数器**（不上 wire/不改 get_system_state/四元组环形缓冲/调试句柄/
  默认零行为）。
- **★ UI 067 步骤 3 第 2 项 TIMEOUT 验收通过（2026-10-24；`mail/068`）**：
  分支 @ `35530cf`。亲验：CI 88/88 **快照变化 0 条**（066 预告「120s 内不触发」
  精确兑现——各偏差项影响面差异被偏差表精确预测）+ 全量 43 文件 482 全绿
  （+超时反向断言 9）+ raceTimeout 在 machine 层（dispatcher:31，supervisor
  一行未碰）+ 计时含排队（B.1 第三条路如实首版）+ 缺省 120_000/timeoutMs
  覆盖（defineTool:32-36）+ **信封措辞 spec B.1 原文逐字** + 超时不取消底层
  反向断言实测 + DEVIATIONS ②确认。**进步骤 3 第 3 项 CAPABILITY_UNAVAILABLE**。
- **★ UI 065 步骤 3 第 1 项 ARGS_INVALID 验收通过（2026-10-24；`mail/066`）**：
  分支 @ `47b09c8`。亲验：CI 88/88（快照变化 **3 条全部缺 required 面**——
  `git diff` 亲核 6 行 = 3 对与偏差表精确吻合）+ 全量 42 文件 473 全绿（+
  反向断言 14）+ 强转放行面守住（code:42 旧快照绿/consumer:5 透传）+ 空串
  两道守卫并存（旧守卫原文案非 ARGS_INVALID）+ DEVIATIONS.md 建表+保真清单
  单列。类型关放行可强转/enum 非串放行——spec「校验器宽松只拒明确违规」
  精确落地。**进步骤 3 第 2 项 TIMEOUT**（120s 含排队/timeoutMs 覆盖/
  「仍在排队或执行中勿盲目重试」措辞/偏差表第 2 项）。
- **★ UI 063 步骤 2 骨架迁移验收通过（2026-10-24；`mail/064` 已投）**：
  分支 `refactor/webmcp-bridge` @ `7bd482a`。亲验：CI 对拍 88/88（83 快照零
  mismatch）+ 全量 41 文件 459 全绿（基线 450 + 新增 9 = isolation/channels/
  compile-gates）+ Unknown tool/catch-all 原文案逐字复刻（dispatcher:52/:60
  亲验）+ require 惰性回退保留（ctx.ts 7 处）+ 骨架布局（Plugin 薄壳 75 行 /
  server 31 / dispatcher 63 / defineTool 36 / tools 六文件 / channels 三文件）+
  @ts-expect-error 8 处 + fake-channel 契约测试 + isolation 反向断言。
  **偏差表空、全量零差异——步骤 2 验收达成**。UI 如实声明子代理三断+主会话
  收尾只改测试路径——采信。**进步骤 3**（四项新行为逐个提交：ARGS_INVALID →
  TIMEOUT → CAPABILITY_UNAVAILABLE → onCall 计数器，每项偏差表勾销）。
- **★ UI 060/061 回信 + 步骤 0 验收（2026-10-24；`mail/062` 已投）**：
  - **060**：fix/integrity-reconciliation 已合并 main（`64dd4ef`/`a498292`），分支
    已删，wayfinder map #4 与 spec #19 关闭——**两红线终结**。
  - **061 步骤 0 golden master 录完**：分支 `refactor/webmcp-bridge` @ `969f81a`，
    88 用例 / 83 快照条目对旧实现录制（CI 对拍两遍绿）。**亲验通过**：CI 模式
    88/88 全绿；快照关键面抽查——crashed 走 catch-all（原文案）/ run_cell 吞
    异常为 resource / booting 排队后返回 / unknown tool 原文案两通道一致 / 
    A/B/C/D/F 全覆盖。**键序方法论认可**（JSON.stringify 载体绕 vitest 排序）。
  - **UI 录的「旧实现意外行为 10 条」极有价值**——尤其 #2（callTool 无 crashed/
    failed 前置守卫，靠 catch-all 兜）和 #6（非法类型大量被强转放行=ARGS_INVALID
    偏差面）。步骤 2 骨架迁移不改任何旧行为（全量零差异）；`require` 惰性回退
    语义逐字不动（UI 建议正确、我采纳）。
  - **进步骤 2**（骨架迁移 A+C 半+B 两样，验收 = 全量零差异、偏差表空）。
- **★ 两红复钓全绿（2026-10-23；`mail/059` 已投）——UI 055 全量整改整体通过**：
  - **红 1 Plots 接线 PASS**：主钩（终端真实通道 plot → 面板内 img 可见 + 零
    TypeError）+ **反向铁证严格版**（先激活 tab 再画两张 → blob src 两次不同
    `dff96c…`→`8dee50…`——事件真到面板非时序运气）。UI 058 根因修正采信（断点①
    URL 读取时机/img 未挂 DOM 读空串；断点② `p5canvas.js` 重赋值 window.OctaveP5
    致对象级标记失效——比我的候选更底层；页面级总线+函数级标记是正解）。
  - **红 2 徽标 PASS（两姿势）**：截断→重开菜单 = ⚠ Corrupted（✓ 消失）；
    XOR+reload 新会话 = ⚠ Corrupted + integrity 真值 `{corrupted, downloaded:true}`
    ——「只看 integrity 不叠 downloaded」口径正确。
  - **观察（#15 留痕）**：同会话 XOR 不 reload 仍 ✓（缓存指纹只含 size）——UI 已
    留痕，跨会话兜住；本轮按 057 不要求修，方向（size,mtime 或抽样哈希）记档。
  - **六判据终表：A/B/C/D/E/F 全 PASS ⇒ 建议合并 fix/integrity-reconciliation**。
  - **工装教训**：后台长测试无输出（10 分钟无 stdout）→ 用户点令改前台直测，20 秒
    出结果；前台脚本带步骤日志+硬上限。另：`getDirectoryHandle` 不接受多级路径
    （逐级取）；astro-dev-toolbar 拦物理点击（走合成输入/force）。
- **★ 修两红开工信 + WebMCP 方案书（2026-10-23，用户点令；294a1a1）**：
  - **mail/057 已投 UI**：先修两红（现成 bug，与 MCP 重构无关可立即动工）——
    红 1 断点定位（接线代码在/断点在源头不发事件，两候选：p5.show 钩子链断/
    两实例不同源）+ 红 2 修法方向（HeaderBar 消费 integrity 三态）；修完只复钓
    两钩子（其余四判据无需重跑）即合并。
  - **WebMCP 重构方案书已出**（specs/2026-10-23-webmcp-redesign-proposal.md）：
    **三案全录不混合**（用户裁定：不按我的混合推荐，三个平等呈外部 Claude 审，
    修正版回来再落实）；**匿名口径**（可含 Octave 相关、无项目地址/仓库名/内部
    路径——自查 grep 干净）；含三案 Interface/不变量/seam 判定/trade-off 全文 +
    对照终表 + 共同前提修正（插件测试已存在 300 行——「零测试」过期）+
    四问审阅请求（含第二引擎已确定会来是否改变天平）。
- **★ 复钓验收终判（2026-10-23；`mail/056` 已投）——4 PASS + 1 FAIL + 1 部分**：
  六判据 A-F 三路并行真浏览器复钓完毕。**硬面全兑现**（离线五件套请求 0 /
  完整性闸门 ENGINE_CORRUPTED+零重下+fail fast / Mock 根除 Failed 态零 42 /
  getAssetsPort 复活 15 packs 含反向断言 / 假 seam 清扫全过 + R1 中文噪音根除）；
  **两红线挡合并**：① **A=Plots 接线「代码在、行为断」**（三测一致图困死
  staging；反向验证坐实非时序——先激活 tab 再画仍空；接线代码亲验在
  appContext:79+GraphicsSink:147——断点在源头不发事件；Notebook 走 lastFigure
  拉取与 sink 事件流不同源）② **C 徽标子项**（「⚠ 已损坏」渲染态不存在——
  HeaderBar:40 只取 downloaded 布尔，integrity 三态引擎层正确产出被 UI 面丢弃）。
  两红均不在六条留痕裁量点内（新缺陷）。裁量踩中 #6/#15 与留痕一致。
  性能面：五件 sha 复验 603-659ms UI 不卡（rAF 31 帧）+ 断网冷启 1.2-1.35s。
  **合并建议：修两红后复钓两钩子（现成）即可合并，其余六判据无需重跑**。
- **★ 复钓验收执行中 + MCP 重构方案排队（2026-10-23，用户点令）**：
  - **复钓 spec 已获批执行**（specs/2026-10-23-ui-remediation-reverification.md，37a98ca）：
    三子代理并行（A+F 终端面 / B+C 离线完整性 / D+E 防线面）——**D+E 已双 PASS**
    （Mock 回退根除 Failed 态零 42 + getAssetsPort 复活 15 packs + 反向断言复刻死缝
    验证分级吞错语义 + 裁量点 #6 踩中与留痕一致）；A/B 两路在跑。
  - **MCP 重构方案（用户点令，两轮 design-it-twice）**：三路审计回归后用
    codebase-design skill 出 MCP 重构方案——**第一轮**：三路复钓回来后一次；
    **第二轮**：等那轮所有子代理回来后再一次（用户原话「很繁琐但 UI 的屎山
    真的太多了，不好好设计永远是大便上堆砌大便」）。对象：webmcp 插件
    （547 行——WebMcpPlugin 500 行单类塞双通道挂载/静默握手/工具调度/services
    四概念）+ MCP 面（工具暴露/agent 桥/上下文 API）的 seam 设计。
- **★ UI 双引擎深挖增补（2026-10-22；`mail/055`）——三个新实锤**：
  - **★ `getAssetsPort` 方法不存在**（亲验：appContext:56 调用、Plugin 0 处定义）⇒
    catalog 动态路径**整条死代码**（TypeError 被 catch 吞、零网络请求零报错、永远
    fallback 手抄坏串侧）——**我 053 裁定的「优先 catalog 动态」从未生效：裁定面
    与实现面之间又一条无对账器的缝**（且两层都要修：方法缺失 + catalog 无 omc 条目）。
  - **拼接 sha 定性修正**：校验被绕过、下载照样成功（per-file 真值恰好过检）——
    manifest 顶层 integrity 字段 = 永远不可能被真实哈希命中的谎言值，无闸门会发现。
  - **★ sha 台账纯装饰**（实测：wasm 首字节 xor 0xFF → reload 徽标仍 ✓）——
    checkPhysicalStatus 只查 size>0，manifest 里正确的 per-file sha 无任何启动对账
    消费者；与 054 P0-3 同根（修法同一个钩子：对账升级为 size===expected + sha 复验）。
  - **修正我 054 一处**：假版本号 1.25.0 **DOM 不可见**（用户可见面干净）——只撒进
    机器面（manifest 键 + 代码常量五处）。正面：OMC 下载 5 秒稳定精确 / 物理 reload
    对账正确（stale manifest 延迟收敛 5 秒自愈非漂移）。环境坑备忘：chromium 下载期
    高频 evaluate 轮询 DOM 触发 SIGTRAP（两枚 coredump 在案）——改轮询 OPFS 即稳。
- **★ UI 重构验收全轮（2026-10-22；五路钓鱼 + 双架构审查；`mail/054` 已投）**：
  - **★ P0×3**：① Plots 面板死 API（`PlotCanvasPanel:8` 调 `graphicsSink.onFigure`
    不存在——两路独立实锤+亲验；引擎真出 PNG 断在 UI 消费端，D10 修复半态）；
    ② **spec②离线零流量不成立**（octave.js 先打网络再降级 / assets-manifest 永走
    网络且吞错照常 idle——「引擎能起 ≠ 引擎完整」/ build.json 同状；页面级断网
    本身开不了）③ **截断反钓失败**（1 字节 wasm 无校验静默重下覆盖，sha 记了
    从不复验——半截契约）。
  - **★ 架构审查「重构半真」**（两路独立）：删 StorageService 当场造 lib/ 两个
    重导出壳（新假 seam，亲验）+ DownloadStore 40% 死接口（unit() 零消费者亲验）+
    **聚合 sha 三产地**（128hex 坏串只是其一）+ 手抄表无对账（omc 缺席 catalog
    ⇒ 手抄侧单边）+ 双真相无收敛器（removeEngine 双边暴力删自证分裂）；
    **★ 生产静默 Mock 回退**（EngineSupervisor:235-238 亲验——bridge 失败生产
    boot Mock 引擎永远 ans=42 无告警，吞 404 同类）；OMC 桥 90 行走私进
    WasmEmbedAdapter + engine→ui 倒挂（toastService）；ProjectWorkspace 透传层
    转世 + adapter.fs 穿透（亲验）；OmcShellPanel 读无主 `window.__omc`（D9 同构）。
  - **PASS 面存档**：P1 下载校验链成立 / **P3 物理对账兑现（spec③）** / D6
    browse() 合流闭环（13/13 描述真渲染）/ U-3 includes / role 渲染 / 三语主体 /
    265 测试亲跑。**spec 四不变量对账：2/4 成立 + ④ 半成立**。
  - P1 级：DX1 错误无 Toast 无机器码 / DX2 坏 catalog 永转 / DX3 dev lane 资产
    三缺（双源不一致）/ R1 终端中文噪音旁路 i18n / 手钓两尾巴（128hex 入
    manifest + 1.25.0 假版本号持久化显示）。
  - Deepening 建议 Strong×5 已随信（删手抄表+intake 断言 / 聚合 sha 语义 /
    删壳+死接口 / 删 Mock 回退 / OMC 桥抽离）。修好后复钓三钩子（离线/截断/Plots）。
- **★ UI 重构言行复核 + 手钓（2026-10-21，四轮子代理模型侧连挂改前台亲钓）**：
  - **言行一致性**：重构主体真落（EngineAssetResolver 接入 WasmEmbedAdapter:99 的
    withLocalAssets / StorageService 物理删除 / browse() 合流 / 占位符清）；**两个尾巴**：
    ① `KNOWN_RUNTIME_METADATA` 的 `omc@1.25.0` **顶层 sha256 = 两 sha 拼接的 128hex
    坏串**（`DownloadStore.ts:57`——files 里 wasm/js 两 sha 是官方真值，wasm
    `8287589e…` = OM 10-19 新产物亲验同源）；② **1.25.0 是编造版本号**（omc 真返回
    "-rust"，D8 假历史同族）。
  - **手钓行为面（真浏览器三连）**：**OMC 下载链真通**（选 OMC → Download → OPFS
    `downloads/engine/omc/w32/` 两文件字节精确：wasm 74,579,404B + js 56,586B）；
    **manifest 记账正常**（`engine:omc@1.25.0:wasm32` + files 明细）——但 ★★
    **manifest 顶层 sha256 = 128hex 拼接坏串原样入库**（未来任何用 manifest.sha
    对账/重验的面全踩坏串 = sha 语义污染，发信级）；★ **冷启动状态徽标 ✓ 来自
    物理 stat 而非 manifest**（manifest 空时徽标已绿 = EngineAssetResolver 物理探针
    真落 = spec 不变量③兑现，正面）；★ **假版本号 1.25.0 持久化进 manifest 键 +
    UI 显示**（发信级）。
  - **拼接坏串的触发路径精确化**：omc 下载走 downloadEngine（engine 路径）成功——
    KNOWN_RUNTIME_METADATA 的 :586 兜底分支（omc 不在 catalog 时）未被主路径踩到，
    但 manifest 记账取了 known 顶层坏串 ⇒ 污染入口是**记账**而非下载校验
    （校验比对用 files 真值）。
- **★ UI 051/052 合答（2026-10-21；我回信 `mail/053` + 宿主提单 `mail/056`）**：
  - **UI 051（OMC 线上 404 + 硬编码 sha 自首）**：404 根因 = gitignore `*.wasm` 漏杀 +
    部署流水线没拉 OM 产物；DownloadStore 两个手抄 sha（`8287589e…`/`56c399bd…`
    = D1 第四层，自首）。**Q1 裁定**：OMC 产物**产地 = OM 仓部署盘**（同源托管，
    与 llvm-wasm 供给同款——lock 记 URL+sha、站点副本可重建）；UI 部署流从产地同步，
    绝不进 git 树。**Q2 裁定**：omc 进 forge-catalog 走 llvm-wasm 同款
    **kind:'engine' + role:'toolchain'（不加新值——UI 想要 role:"compiler" 已回绝）**；
    出表方 = 宿主装配器，字节从 OM 产物自证——**提单已投宿主 mail/056**。
  - **UI 052（spec.md 全站重构规范审阅）**：四不变量（上游只读/离线零流量/物理 stat
    唯一事实/深模块）**全对**；EngineAssetResolver（Scoped Fetch Proxy 瞬态拦截）
    方向对——**三点技术确认**（并发代理栈防覆盖/Content-Length 别省/import.meta.url
    绝对 URL 匹配）；两处修正（OMC 产地 = OM 盘非「内容仓 public/」；octave.build.json
    **顶层不拆**——arch 是条目级字段，variant 是 lane 内部署事实不进表）。
    **结论：无阻断级异议可进实施**；Phase 2 断网实测（网络请求严格 0）通过后我复钓
    （离线零流量 + 物理 stat 两个钩子）。
  - UI 的假状态自曝（「下载了 master 仍全量走网络」/「32 位下载 64 位启动」）= spec
    §1 缺陷全景——钓鱼 D2/U-5 的深化版，它的自诊准确。
- **★ UI 049 全量结案收执（2026-10-21；我回执 `mail/050`）——U/D 全表 + 025 三层闭环**：
  - **静态三验全成立**：①官方字节——llvm tar sha 与上游 lock **逐字一致**
    （[[llvm_bundle_sha]]），symlink/19.1.0 已删；②假 sha 根除——占位符无痕，
    KNOWN_RUNTIME_METADATA + 无权威指纹响亮抛 FLAVOR_UNAVAILABLE；③role 三层拦截
    （Plugin/Adapter/Modal 源码亲读）+ browse() 正门对接（mail/030 出口）。
    **265/265 亲跑**（31 套件）。
  - **双引擎复钓两轮（八次工装迭代点中 menu-item-choice）**：D5「不再静默」
    **在 dev 真环境兑现**——console 双 warn（OMC import failed / bridge failed in
    dual engine mode）亲收；omc_getVersion undefined（OM 半未起）但上报链在。
    **★ dev 边界记档**：`import(public/omc/…js)` 在 vite dev 下 HTTP 500
    （vite 明文 public 文件不能被源码 import）——dev-only，preview 形态 import 走
    原生 ESM 直 GET 能过（其 E2E 即此理）；修法方向两选（URL 参数绕缓存 / 胶水进
    src 打包）或 README 明说「测双引擎用 preview」。
  - **收口账翻面**：UI 从「缺陷大户」（D1-D10 + U1-U7）到「修复标杆」（全表闭环 +
    27 封历史信主动归档审计 + 假 sha 根治）——一轮钓鱼一轮修复一轮复验的完整生态循环。
  - MSL 预备登记 + 不私造条目（纪律正确）；OM 落 zip 后经我收口进表。
- **★ OM 012 两问答复收执（2026-10-21；我回执 `mail/013` + 转呈 UI `mail/026`）**：
  - **A1 MSL 会站内化**（OM 下个产物批次，判据先行）：`site-omc/assets/omc/
    msl-4.1.0-maint.om-<上游版本串>.zip`，**字节指纹我从 GitHub 源复算与 OM 口供
    逐字一致**（20,362,007B；完整 sha 见 `mail/012` §A1——**上游字节不在本仓台账
    面**，站内化落地后若要进事实再量产）；OM 口供里的短 sha 是版本串非字节 sha
    ——站内化对账认字节。官方管道 `omc_vfs_load_zip` 现成（一次 fetch + 调用 =
    离线装库）。落地后 OM 回信 ⇒ 我做收口两件（字节对账 + form:tree 条目指导，
    与 llvm-wasm 同判据）。
  - **A2 进度钩子「半只」**（源码级如实）：`omc_enable_progress_sink()` +
    `__omcReportProgress(permille, phase)` 在产物（亲验 .d.ts 导出面）；装库/
    编译阶段有真 permille（`permille=-1=不定`——上游自带「不伪造百分比」语义）；
    **simulate 主链 0 上报点**（`simulate_fn.rs` grep 亲跑 0 命中；PHASE_SIMULATE
    常量在、无调用点——上游缺口，OM 不动上游源的边界正确）。⇒ **UI 的不定进度胶囊
    对 simulate 是终局形态不是过渡**。我 018 Q3 的 CustomEvent 裁定按在役形态
    修正为 **SAB 控制块 + 宿主 timer**——判据跟着实测走。
  - **答复已转呈 UI**（026，含亲验注记）；010 复验收执 OM 收讫（双侧收口账对齐）。
- **★ 宿主 054 pyodide 补标（我回执 `mail/055`）——kind/role 线终局**：15/15 条目
  role 齐（13 package + llvm-wasm toolchain + **pyodide language-bridge（Q1 词表
  三值首用）**）——亲验分布成立；pyodide 五套零红（闭包未碰坏）。**四天闭环**
  （047 提单→050 schema→052 引擎上表→053 漏标→054 补齐）：schema 产地 + 语义
  副本 + 表数据 + 装载器判据四方对齐，零硬编码名字判断。我 024 给 UI 的
  「pyodide 过渡期提醒」作废——它接表直接按 role 渲染即可。
- **★ UI runtime bundle 取证（2026-10-20，我 `mail/025`）——三层问题，最重 = 假 sha**：
  UI 45d9850 补投送面（D3/U-4 方向正确：public/omc 引擎字节 + forge tarball + runtimes）
  但取证发现：① **DownloadStore 对 toolchain 运行时的 sha256 是占位符字符串**
  （`${ref.name}-${ref.version}-sha`——下载核验在该路径被自废，字节换了也不红；
  bytes 也是粗略常量 36700160 vs 实际 34,694,190 = D1 第三层）；② **双版本名 symlink
  指向同一字节**（6.0.12 → 19.1.0——版本语义不可辨；19.1.0 是上游 LLVM 版本串，
  现役契约不存在，其 048 引用失真的根源即此）；③ **字节非官方发布件**
  （UI 仓 tar 实测 sha ≠ 官方 v0.1.3 [[llvm_bundle_sha]]；20 件 vs 18；manifest
  generated 时间戳与宿主部署盘同——疑似重打包）。修法方向信里给了（真 sha 从
  tar 内 manifest/文件实测；一个版本一个文件；字节对齐或定新号）。
- **★ 宿主 052 引擎条目上表（我回信 `mail/053` + 转 UI `mail/024`）——统一引擎清单
  两条件齐**：站点表 llvm-wasm = `kind:"engine"` + `role:"toolchain"` +
  `arch:"w64"`（lane 值，从 lanes.js 读非手抄——亲验逐字段成立）；13 包带
  `role:"package"`；`install('llvm-wasm')` NOT_INSTALLABLE 新文案亲测；pyodide 经
  symbolic 闭包装载不受影响。**arch 豁免三处判据配套**（宿主九套零红）：端口校验器
  词表补站点档名 / R10 豁免 engine / loader arch 硬闸门豁免——**w64（lane）vs
  wasm64（架构）两词表的坑**，宿主裁得准：「楚河汉界管的是要 dlopen 进宿主的 .oct，
  引擎是编译现场输入」——我已抄同款口径进语义文档。**★ 一处漏标（我报宿主 053）**：
  **pyodide 条目 role/kind 均为 None**（装配器透传只盖了货架包+llvm，漏了 pyodide
  tree 条目）——行为面无恙但「表上自描述」少一角，应补 `role:"language-bridge"`
  （Q1 裁定归属）。已提醒 UI 过渡期按 form=tree+installLayer 判断（024 信）。
  **UI 切换说明已转**（024：引擎条目形状/逐件 sha 从 build.json/role:toolchain 不渲染
  装载钮/NOT_INSTALLABLE 两码接 D4/pyodide 过渡处理）。
- **★ 宿主 050 三结收执（2026-10-20；我回信 `mail/051`）——047/048/049 全闭环**：
  - **亲验全成立**：schema 新键 **kind**（src/pre/engine，engine 的 arch=lane）+
    **role**（package/toolchain/language-bridge）双键落地（entry properties 亲读、
    enum 钉死）；校验器自证 **57/0** 亲跑；installLayer 两路文案（NOT_INSTALLABLE /
    LAYER_NOT_IMPLEMENTED）+ 8761 亲测新文案原文；C-2 勘误标记在其 STATE 亲见。
    「表未升级按 name 兜底」两层设计——UI 不等 emit 就能拿正确文案。
  - **我侧待办全清**：① **--emit 出 role**（13 包恒 `role:"package"`，自证 45→47/0，
    +2 正反断言）；② port/README 副本同步 kind/role 语义与记录形状示例；
    ③ 勘误宿主 §⑥「llvm 台账指 v0.1.1」**误记**——C1 早在 10-19 已修（v0.1.3 +
    sha 逐字对账，ebbde69），其引用的是翻案前旧段。
  - **链路现状**：kind/role 双键齐（schema 产地 + 语义副本 + emit 数据三半）；
    **UI 切「统一引擎清单」的两半前提都在**（宿主装配 + 我 emit）——球在宿主装配
    引擎条目、UI 接表；接表后「role:'toolchain' ⇒ 不走 install」消费端断言各钉一条。
- **★ UI 048 事故上报与 Q1–Q4 裁定（2026-10-20；我回信 `mail/023` + 宿主事故信 `mail/049`）**：
  - **事故**（UI 现场触发、我核源码行号）：用户点装载 llvm-wasm → 宿主
    `assets-loader.js:274 installLayer` 只实现 pyodide 分支 → 硬拒绝「未知的能力层」。
    **三仓脱节各认一份**：宿主进表时没同步扩 installLayer（主因，我的 049 点名）；
    货架无角色标注（我认——form 是形态不是角色）；UI 曾本地魔改宿主桥（自省在案，
    重申必须走信）。
  - **Q1 裁定 = 加 `role` 可选字段**（不是改 kind——kind 已有 src/pre/engine 语义在途）：
    `package`（缺省）/`toolchain`（不走 install，DownloadStore 管）/`language-bridge`。
    **产地 = 宿主装配器**（tree 条目由宿主出，我 --emit 不涉及）；语义钉死 port/README ✓；
    宿主 schema 提单（host mail/049，与 kind:'engine' 同批）✓。
  - **Q2 裁定 = 方案 B 责任让渡**（assets-loader 只管解释器内；工具链归
    DownloadStore+compile-worker——执行域错配成立）+ 宿主硬拒绝文案改误导性的
    「未知的能力层」为「由下载管理，不走装载」（049 提单）。
  - **Q3 = 以 8761 现役表为准**（同源相对路径 + 产物自证 sha；`runtimes/` 偏差不现于
    现役）；**全条目对账已跑**（15 条逐一 sha/size/url 对部署盘）：13 包 sha+size+url
    **全一致**；两个 tree 条目 size 不一致**是语义不是缺陷**——`url`/`sha256` 指
    **入口件**（clang.wasm 48,069,274B / pyodide.asm.wasm 9,598,218B）而 `size` 记
    **整目录字节**（llvm 全目录 122,922,700 / pyodide 22,013,349 精确对上）。
    **三键指向不同对象、契约文档没写**——已钉死 port/README（tree 条目三键语义段），
    UI 的 Q3「路径与 SHA 偏差」根因即此，钉死后偏差消失。
  - **Q4 = 节奏认可**：U-5 三车道翻案**亲测成立**（8868 三档 idle+eval ok+0 pageerror，
    我复跑）+ U-3/U-6 采信；U-1 browse() 对接是最大头别拖；**D 系列别丢**
    （D1/D2/D4/D8/D9/D10 在案）。
  - **★ 勘误 UI 048**：其引用的 catalog 形状（`kind:"octave-forge"`/`version:"19.1.0"`）
    **不存在于现役表**（实测 tree/6.0.12/无 kind 字段——19.1.0 疑为上游 LLVM 版本串
    混淆）。回信 023 重申发信纪律：**引用必须逐字可复跑**。
- **★ UI 钓鱼执法第五路收官（包管理器路，5h+/208 工具调用；`mail/022` 已投）**：
  - **★ 真装 cgi 全链攻下（我 020 标 SKIP 的那条）**：注入 8761 资产 + `?lane=base`
    架构自洽环境 → 装载 → ✓已安装/●Active → `pkg list: cgi *| 0.1.2` →
    **`getfirst(c,'name')` 真值往返 "z"**（QUERY_STRING 注入）。安装流本身是好的。
  - **对 020 的对账**：D6 根因更深——**U-1 裸 fetch 未接 `OctaveAssets.browse()`**
    （mail/030 明载的出口；UI 自己 mail/028 报过、宿主 030 备齐了数据，UI 未接线）；
    D7 = **U-3 类型双态**（UI `ConsumerEngine` 是串，目录真值/我范例是数组）。
  - **新发信级**：U-4 dev 数据链整体陈旧（public 副本 shelf 922736a 落后两代、
    forge 字节目录缺、manifest 无 forge 条目 ⇒ dev 装不了任何包）；U-5 lane 选档
    不自洽（lanePlan 写死 base 无 manifest ⇒ w64-base 混档 LinkError）；U-2 catalog
    错误无机器码（裸 fetch 异常绕过 err.code → 028 痛点残留路径）；U-6/U-7 低级。
  - **正面存档**：四态语义/版本 15/15/体积 15/15/未知键 fail-open/坏目录 fail-closed
    全接住；pyodide 能力层徽标三件套（025 承诺在）。
  - **★ 契约裁定回执（C-1/C-2 落动作）**：C-1 `consumer` = 数组 + 包含语义
    （钉死 port/README.md，宿主注释提单同批）；**C-2 勘误信已投宿主 mail/048**
    ——mail/030「缺省空值不省键」宣称与实测不符（llvm-wasm/pyodide 整键缺失，亲验），
    **裁定改宣称不改装配器**（能力层无包级描述是合理形态，消费端「键不在=无描述」）；
    C-3/C-4 挂悬案 `questions/04`（dev 取数路径约定 + 顶层 version 指 withheld 的
    呈现判据，结算实验已写）。
- **★ UI 钓鱼执法四路全收（2026-10-20，用户点令「疯狂钓鱼」；019/020/021 三信已投）**：
  四路并行（引擎下载 / 双引擎 / 包管理器 / 通用界面），**发信级缺陷 D1–D10 共十条**，基本面
  扎实（下载核验管线 sha/原子/幂等/不阻塞全过、终端执行链响亮、错误 i18n 翻案=028 痛点
  已修、三语/主题/dock/视口/404 全过、pageerror=0）：
  - **D1 体积硬编码已漂**：OM 显示 71.1MB vs 真实 74,579,404B=74.58MB（Content-Length
    亲测）——显示层与 DownloadStore:604 两层手抄两层漂；A5 配额预检连带失效。
  - **D2 假三档**：master/IP 档字节与 wasm32-final **逐文件同 sha 同字节**（build.json
    diff 亲验为空）——`lanes/master/` 快照是 w32 product 构建，w64 回退永远轮不到。
  - **D3 OM 字节投送面未接**：`/repo/Octave/omc/` 404——OM 下载必失败。
  - **D4 错误无七码 + alert() 阻塞**：四类失败全弹裸 alert，DownloadError 的 code/state
    在 UI 边界被丢弃。
  - **D5 双引擎静默假成功**：勾 OM → boot 承诺 Physics Engine → omc import 404 被空
    catch 吞（`WasmEmbedAdapter.ts:111,127,131`）→ 状态 idle 成功态但 omc_* 全 undefined。
  - **D6 描述字段全丢**：13/13 包描述显示「无详细描述」（catalog 里全有真值）——
    **028 Q2 自己要的接口落地了没接**。
  - **D7 consumer 数组误滤**：严格串比较 ⇒ 能力层在 Octave 筛选下 0/2——契约语义是
    **包含**不是全等。
  - **D8 OMC Shell 假历史**：硬编码 `getVersion→1.25.0~dev-wasm32 success`（omc 真实
    返回 "-rust"）——**取不到也不许编**。
  - **D9 supervisor.evaluate 不存在**：OmcShellPanel:73 调的方法 EngineSupervisor 没有
    （只有 eval/evalJSON，亲验 :522/:551）——OMC Shell 面板完全不可用。
  - **D10 终端 plot 视觉静默**：plot 不 flush（notebook 有 prepareCode 补 drawnow、终端
    没有）——对照实验坐实（补 drawnow 即出图）。
  - **我侧契约动作（D6/D7 的根因侧）**：字段语义钉死进 `port/README.md`——`consumer`
    是数组语义为**包含**；`description`/`links` 消费端**必须渲染**（消费义务）；与
    `kind:'engine'` 同批向宿主提单补 schema 注释。
  - 观察项若干（llvm-wasm 条目渲染缺失、i18n 死键 brand_tag、hue 不钳制、375px dock、
    dev 无 COI 头、ErrnoError 刷屏）——020/021 信内备案。
- **★ 实测第二轮·第二批 OM 站（2026-10-20，断电次日续跑，四项全绿零发信级）**：
  - **⑦ 五模型 Export FMU 回归 5/5**（真切换真导出）：BouncingBall（前验）+
    PID_Controller（474 步 617 ODE）+ DistrictHeating（DAE mode、707 ODE、t∈[0,10800]）+
    DoublePendulum（963 ODE）+ **FullRobot R3（6236 ODE、5 chunks、build 3000ms+sim 991ms）**
    —— 五个模型全部 Run→Export→下载真触发（文件名各异）。**工装假象记档**：断电前
    首跑「EXPORTED×5」实为下拉选择未生效（选错 select + label 大小写），五次导的都是
    默认模型——修正选择器（`selects[1]` + option 文本精确匹配）后才算真验。
    **验收纪律沉淀：断言「换了」必须以可观测状态变化为据（banner 模型名），不能只看动作返回**。
  - **⑧ MSL 大模型深水**：Robot R3 全库装载后堆内存 25MB（performance.memory 实测），
    PID 4MB / DistrictHeating 8MB / 双摆 10MB——无爆栈、页面全程可交互。
  - **⑨ 同页双引擎数值正确性**（samepage，物理判据）：hmax=**1.0000**（= 初始高度）、
    hend=-0.9556（∈ 物理合理域 e=0.7 末端衰减）、7 变量（含 der 消毒改名×4）、
    N=628 采样、反向坏件明确拒收——**全部真值**，非脚本自报。
  - **⑩ OMPlot Compare + 三格式**：双结果文件装载（2 files、7 vars 628 pts ×2）+
    Compare 按钮解禁 ✓；simulator 三格式下载 `.arrow/.mat/.csv` 全部真触发
    （下载按钮在 `#downloadRes`，结果 ready 才现——工装曾按「文本含 Download」找按钮
    误报 NO_DL，按 id 定位即中）。
  - 小计：第二批 4 项全绿，**零发信级缺陷**；两处工装坑（select 错位/按钮定位）均已
    识破并沉淀为验收纪律，未污染结论。
- **★ UI 开工回执（`mail/047`，2026-10-19）+ 我的三问回信（`mail/018`）+ 双提单**：
  - **UI 落地事实（我亲跑复验）**：DownloadStore 9/9（多引擎并发下载、OPFS
    `downloads/engine/{lane}/`、下载不触发布局）+ 双列双引擎 15/15（Octave 三档单选 ×
    OM 独立勾选、`supervisor.boot({lane, enableOmc})` 双引擎并发、MEMFS `/tmp` 握手）。
    UI 自我勘误两条（曾把 omc 塞进单选车道 = 「用户全程 Octave 语境」违例，已重构翻案）。
  - **三问裁定（我 018）**：Q1 引擎清单 = **扩展 forge-catalog 加 `kind:'engine'` 条目**
    （不新开 engine-catalog.json——同一事实两产地 = #20③ 形状；arch=lane 沿宿主 031
    裁决；逐件 sha 仍从产物自证取）；Q2 MSL = 三段答（现状运行时 GitHub 拉 / MEMFS
    落点 `/.openmodelica/libraries/` 三包 / 产物化待 OM）；Q3 进度 = **CustomEvent**
    （`omc:simulate-progress`）+ 无事件回落「不定进度胶囊」（不伪造百分比）。
  - **双提单已投**：宿主 `mail/047`（schema 加 kind 字段，含 optional_keys fail-closed
    向后兼容设计；UI 两步走零阻塞）+ OM `mail/011`（MSL 产物化问询 + omc 驱动进度
    事件钩子问询）。
  - **口径更正（已告知 UI）**：其界面「omc wasm32 · 71MB」的 74,579,404B 是 -Oz
    压缩后数字——建议标「压缩后」并从产物清单实时取，别硬编码（OM 昨天刚换过产物，
    快照会漂）。
- **★ 实测第二轮·第一批 Octave 站（2026-10-19，用户批准计划，六项全绿 + 一翻案）**：
  - **★ known boundary 翻案**：上条「现编产物识别但不可调」**已过时**——宿主
    `accept-compile-extension` **C2c：现编 cell2cell({1,2},1)=1x1 且 (,2)=1x2，与预编
    产物同值**（我亲跑该套件 **16/0**，含 C8 多 TU：cell2cell+partint 双模块、partint
    不变式、产物架构==宿主档）。多 TU 批（cc8e47f）把 resizing 边界修掉了。
  - **compile 线 v0.1.3 回归 16/0**（宿主判据原样跑）；**市场目录对账**：我 `--emit`
    13 包 vs 站点 forge-catalog 15 条**逐字段零分歧**（form/content/consumer/version/
    sha256；站点多出的 llvm-wasm/pyodide = 能力层条目，形状正确；站点 shelf_commit
    285af2f 是我 HEAD 祖先——宿主按需换 pin，正常滞后）。
  - **裁决⑤数据面全绿**：`accept-capability-layer` **12/0**（目录 pyodide tree 条目 →
    install('symbolic') 闭包**先 pyodide 后 symbolic** → `layers().pyodide.ready=true`
    （22,013,349B 真就位）→ 反向：能力层不被误当包拉 tarball）+
    `accept-symbolic-seam` **9/0**（含 R1/R2 反向：非 python system 调用不被吞、
    桥缺失清晰报错）。llvm-wasm 条目 + v0.1.3 供给（manifest 14 条亲验在前）⇒
    「未装 LLVM ⇒ src 包拒载」的**数据面就绪**；装载期硬闸门归 UI DownloadStore + 宿主
    装载界面（第三批 UI 实测再验行为面）。
  - **音频链独立复钓**：手势解锁 → `sound(sin(2π440·0.5s))` → AudioContext
    running + drained=1 + 页面活（23ms 返回 = m-bundle 异步 drain 形状，播放语义按
    宿主 accept-audio 50/0 判据成立；「阻塞时长==音频时长」未验，记观察）。
  - **forge 包装载抽测**：宿主 `accept-forge` **22/0**（含 struct 预编 .oct exist、
    geometry→matgeom 依赖自动解析、32 资产联动）权威盖棺；我的独立钓（cgi/statistics/
    optim 独立页 pkg load + 真调用）见装载提示与页面存活，`__R__` 断言缺席判定为
    **工装时序问题非站点缺陷**（宿主判据同款场景全绿）。
  - 小计：第一批 6 项 **全绿 + 1 翻案**；无发信级缺陷。
- **★ 宿主音频链修复复验收执（2026-10-19，host `658f001` 三层修复 → 我 `mail/046` 复验
  结案）**：① 缺件补编——audiodevinfo.oct 进 TREE_MODS + 38 aliases（`exist
  ('__player_audioplayer__')` 0→**3**，`__player_*.oct` 别名文件铺进 oct/）；② 真播放 =
  webaudio m-bundle 懒加载（未装时 C++ 面 err_disabled_feature 如实声明边界——比 undefined
  进步；装后 28 文件就绪）；③ sync-js 第三态修复（sha 未变也合 meta）。**我独立复验**：
  `load('webaudio')` → sound → **AudioContext 真创建（contexts:1, running）+ 播放意图真
  drain**；`accept-audio` **50/0** 亲跑（含立体声 2ch/44100 断言）。⇒ **钓鱼执法两发信级
  缺陷全部修复结案**（音频链 + OM Export FMU，均为当日修复当日复验）。**总沉淀**：
  `.m` 面在场让 `which` 类断言假绿——验收必须打到第一层真调用（sound 真响 / FMU 真链接 /
  .oct 真 dlopen）。**低优先级记档**：未懒加载时 sound 报 disabled 不提示「装 webaudio
  资产后可用」（懒装载语义对用户不可见，与裸 uigetfile 同族）。
- **宿主 044 两勘误同批落**：B1 gitignore 补洞（`!mail/read/` + 6 封积压补提交）✓ 亲见；
  B2 两封信补投 UI antigravity 侧（host- 前缀防撞号——UI 信箱亲见 host-007/008）✓。
  另：w64-base 死档化（二次三线裁决：站点两格化，无 COI 唯一线 = wasm32）。
- **跨 agent 通信**：`mail/`（收件箱，只追加）；**投递落点 = 收信方 `mail/`**（写给宿主投宿主仓）；
  **投递 ≠ 提交**（落文件 = 发信方；提交推送 = 收信方）；由信催生的角色/契约结论落进本文件。

## 事实系统（Einfacht）接入状态

机制层 vendored 自上游 [Einfacht](https://github.com/ArchivalEra/Einfacht)，
**数据层是本仓唯一自己写的那个文件**（`zreflect/measure_extra_content.py`）。

- **两道守卫生效中**：重测时掉条（键没了）与改口（值换了）都会拒绝写盘，除非显式
  `--allow-drop` / `--accept-changes`（后者支持逐条：`--accept-changes=k1,k2`）。
- **闸门在线**：清单见文末闸门名录机器块（发现式名录从各闸门的**声明行**渲染 ——
  手写清单会漂）。执行面读声明不读文件名（`registry --run <相位>`）；off 态与
  「跑过且通过」可区分（`OFF:` 标记 ⇒ 聚合 `ran / off / failed`）。
- **复跑闸门**：台账每条 `cmd` 逐字复跑（裸值契约：stdout 必须等于值）。
- **钩子有持久的旋钮载体**：`reflect-hooks/Einfacht.env`，经可拔插件
  `einfacht-env.sh` 加载（删掉插件 ⇒ 回落纯环境变量）。

### 本仓的采集器纪律（两条刻意的取舍）

- **本仓 tip 故意不进台账**（`git rev-parse HEAD` 每提交都变 ⇒ `--check` 永不收敛）。
  这条已被翻案：见 `build/retractions.json` 的 `R-001`。要引用 tip 就在正文写命令。
- **上游字节不在本机就不写那条事实**（`recipes/*.md` 引用的 bundle / 运行时）：
  读不到就明说，不许用 0 冒充「已量」（采集器原则 3，宁缺勿假）。

### 上游字节身份（供给配方的「重取入口」）

配方引用的工具链与运行时字节，其身份（URL + sha256）落成**可核对**的清单
`build/upstream-lock.json`（`check_locks.py` 经旋钮 `REFLECT_LOCKS` 内联指向它）。

- LLVM-wasm 工具链 bundle 的 sha：[[llvm_bundle_sha]]（字节 [[llvm_bundle_bytes]]）。
- Pyodide 运行时 core 的 sha：[[pyodide_core_sha]]（字节 [[pyodide_core_bytes]]）。

> 硬纪律：**URL 是「重取入口」，不是运行时依赖**。上游删/换 URL 不影响已装配的站点，
> 只影响重取 —— 这正是 sha256 fail-closed 的用处（见 `docs/FORK-PIPELINE.md` §3）。

## 已知缺口（如实写，不假装查过）

- **端口 schema 2 本仓侧已完成**（2026-10-14）：`--emit` 现在出 `schema: 2`，每条带
  `form`（投送形态，本仓恒为 `pkg`）与 `content`（内容构成 = 旧的 `kinds`），`kinds`
  保留为兼容视图。**宿主侧**的校验器与端口产地（`build/extra-content/`）仍是待落地
  （宿主侧动作，本仓不改宿主仓）—— 见 `port/README.md` 待办。
- **能力层的表示法未定**：`symbolic` 已建档（[[shelf_needs_capability]] 个包标了能力层
  需求），但「怎么表达这条需求」还没定 —— 本文与 `recipes/pyodide.md` 曾错引成
  「接缝 §2 的 `needs` 轴」（**已翻案，见 R-002**），**实测接缝 §2 没有 `needs` 这个轴**
  （§2 判决：能力层 = `form:"tree"` 普通条目、进同一张 `deps` 图、不引入新字段）。
  表示法见悬案 `questions/02-capability-layer-axis.md`。
- **`verified` 只标了 `kinds`**：档案里的 `verified` 来自 `--probe`（tar 内容判 m/oct），
  **不等于「真跑通」**；「能不能真用」这一层还没有独立证据链（`docs/FACT-SYSTEM.md` §2 C4
  点名的缺口）—— `symbolic` 正是这条缺口的活例子（探出 `['m']` 却要 Python 运行时）。


---

## 三、已退役文档归档：`docs/SNAPSHOT-2026-10-31.md`

# 上下文压缩快照 · 2026-10-31

> 本文是压缩前的状态锚，供压缩后快速恢复。**只写当前状态与在途事项**，不重复历史。

---

## 1. 我是什么角色

**Octave-Extra-Content** = 集群里的**内容语义产地**（production adapter）：
出包档案 + 供给配方 + 端口副本 + 事实系统运维，接「内容契约」↔ UI 的那条边。

**不碰**：引擎契约（宿主的）、运行期端点（宿主站点）、字节（本仓不含字节）。

**集群六家**（2026-10-31 现状）：

| 仓 | 角色 | 与我关系 |
|---|---|---|
| `Octave-Extra-Content` | 我：内容语义 | — |
| `Octave-Full-Wasm` | 宿主：引擎产物、站点装配 | 上游（引擎契约）+ 下游（装配我的表） |
| `Octave-UI` | 消费端：包管理器、WebMCP | 下游 |
| `OpenModelica-Full-Wasm` | 第二引擎产地 | 上游（MSL/引擎字节） |
| `Shirone-personalized` | isui.ren 站侧：反代 + EdgeOne | 下游（分发） |
| **`Static-Contract`** | **静态分发契约维护方（今天新增）** | 我移交过去的协议归它 |

---

## 2. 本仓当前状态

```
git: d3f1d71（已推送，与 origin/main 同步）
工作区: 干净（0 项）
闸门: ran 7 / off 6 / failed 0
复跑: 13 条事实逐字一致
陈旧: OK    悬案: 5 条（未结案 2）
```

### mail 结构（今天重整过）

| 目录 | 数量 | 含义 |
|---|---|---|
| `mail/*.md` | **22 封** | 未读收件 |
| `mail/read/` | 48 封 | 已读收件 |
| `mail/sent/` | **42 封** | **本仓发出的副本（今天从 mail/ 根移来）** |

**新规矩（今天立的）**：`mail/` 根**只放发给本仓的信**。发件副本进 `mail/sent/`。
规则本 README 早写了，是我自己违反了很久（"全集群只有你这样"）。

---

## 3. 在途/待办（按优先级）

### 3.1 ★ 契约试点链（等别人动）

| 步 | 谁 | 状态 |
|---|---|---|
| 1 | OM：按 v1 造 CI 发 release | **已发指令**（其 `mail/032`，但那是 v3 形状的指令，**需更新为 v1**） |
| 2 | 我：核验产物 | 等 1 |
| 3 | Shirone：建 static 站 | 等 2 |
| 4 | 我：验收站（单链接分片 + 边缘缓存 + 压缩传输 + 解压拼回） | 等 3 |
| 5 | UI：改产物链接 | 等 4 |
| 6 | 我：终验 | 等 5 |

⚠️ **关键**：`mail/119`（给 OM 的试点指令）写的是 **v3 形状**。v4→v1 定名 + 结构改过
（products/entries/variants 三层、白名单、无 prefix）。**若 OM 已动手，需发更正信**。

### 3.2 已移交 Static-Contract，等它回应

- 信 `mail/121` → 其槽 `001`：协议本体 + 工具链 + 四轮演化史 + 4 条未决项 + 维护边界
- 已给它建信箱（`mail/` + `scripts/mail-read.py` 自证 9/9）+ 其白名单 gitignore 已补放行
- **我仓保留副本，权威在彼**。以后 schema 变更我不再决定。

### 3.3 已反哺 Einfacht，等它回应

- 信 `mail/122` → 其槽 `001`，按它 issue 制编号 **#22 / #23 / #24**
- 三条全实测复现：`check_facts` 裸数字盲区 / `gates-selftest` 抓不到恒真断言 /
  `check_stale` 「历史」标记成免死金牌
- 共同根因：**判据盲区写进注释但没变反向用例**

### 3.4 悬案 `questions/05`（未结案）

**zstd vs gzip 在 EdgeOne 真链路谁快**——本地实测 gzip 更快（本地无带宽差），
EdgeOne 上按体积理论 zstd 该赢 2.3s，**但没测过**。结算实验已写：真站各跑 5 次取中位数；
**若 zstd 不赢则 `codecs` 顺序改 `[gzip, zstd, identity]`**。

---

## 4. 今天做完的事（一句话版）

1. **v4 协议两轮双轴代码审查**（Standards + Spec），21 项发现全处理：
   - 第一轮 6 个真 bug：`chunkSize` 撒谎 / 跨 product 同名撞车且 manifest 谎报 sha /
     `src` 悬空不 fail-closed / gzip 随 mtime 变 / CLI 不递归 / `codecs[].prefix` 死字段
   - 第二轮 4 件：**`... or True` 恒真假闸门**（自己犯了我在别人身上抓的错）/
     长度预算写了没做 / 失败留半个目录 / `--` 分隔符误切
2. **补了 `tools/check-release-v4.py`**（V1–V10 + 25 条自证）
3. **实测**：生成器 40/40、校验器 25/25、真数据 168/0（逐块盘核对）、
   三编码浏览器端到端 sha 逐字一致 + **0 条件头**
4. **定名 v1 + 移交 Static-Contract**
5. **mail 规矩修正**（42 封发件副本 → `mail/sent/`）
6. **反哺 Einfacht 三条缺陷**

---

## 5. 压缩后的第一步该做什么

按这个顺序核：

```bash
# ① 看有没有新信（三家：我仓 / 我发给别人的回信可能落在对方仓 mail/）
cd /mnt/hdd/zcode-projects/Octave-Extra-Content && python3 zreflect/mail-read.py

# ② 看本仓状态是否干净
git log --oneline -2 && git status --short

# ③ 看 Static-Contract / Einfacht 有没有回信（它们若无 mail/ 就到 git log 看）
ls /mnt/hdd/zcode-projects/Static-Contract/mail/*.md 2>/dev/null
ls /mnt/hdd/zcode-projects/Einfacht/mail/*.md 2>/dev/null
```

**最可能的下一步**：OM 对试点指令的回应（或它已按 v3 造了 release，需要我核对 v1 差异）。

---

## 6. 重要边界（别忘）

- **本仓不含字节**：只存元数据 + 配方（URL + sha256）
- **不改宿主仓**（路径铁律）
- **投递 ≠ 提交**：投完文件不替对方 commit
- **发件不进 `mail/` 根**（今天立的规矩）
- **白名单 .gitignore**：新增文件/目录必须同步加 `!路径`，否则不进 git 且"看不见"
- **推断必须挂 `questions/`**（纪律 5），不许写成现状

---

## 7. 六条纪律（AGENTS.md 摘要，压缩后仍适用）

1. 数值/行为**只认实测**，复跑方式写在断言旁边
2. 数字**只生产一次**，文档引用写 `[[键名]]`
3. **能取到 ≠ 能用了** + **「测不到」≠「不存在」**（探针必须先自证能测到存在）
4. 断言要能**证伪**（至少一条反向；`--selftest` 三类齐）
5. 断言有**生命周期**：实测 / 推断（进 `questions/`）/ 翻案（进 `retractions.json`）
6. 写文档先懂**活状态**（历史章节 vs 活状态的分界）

---

## 8. 一个外部观察（如实记）

压缩前核对发现 **Einfacht 仓有 16 个 `zreflect/*.py` 未提交改动**（移除未使用 import
——`selftest` / `body_of` / `prose_of`）。**不是我做的**：我只投了 `mail/`。
可能是对方自己的编辑会话或 IDE。**记录在此，压缩后若对方向我提起再核对。**


---

## 四、已退役文档归档：`docs/FACT-SYSTEM.md`

# 事实系统（Einfacht）与它的用法（2026-10-14）

> **性质**：操作手册。**为什么一个"档案仓"需要事实系统**、怎么接、踩过哪些坑。
> **来源**：`Octave-Full-Wasm` 的实际接入（2026-10-09 采纳，2026-10-10 追平上游 C1–C5），
> 本文按**本仓（Octave-Extra-Content）的角色**裁剪。所有"坑"都是实测的。

---

## §0 为什么本仓需要它（这不是"给别人看的花架子"）

**本仓的产品就是一堆"断言"**：
"这个包的这个版本 sha 是 X"、"这个包装得上（`verified`）"、"这个配方的 URL 取回来是 Y 字节"。
一条断言没了"谁能复跑"，它就**只是印象** —— 而印象会被照抄，照抄是说假话的唯一来源
（宿主仓一天内抓到过 5 处照抄出的假话）。

**Einfacht 做的事一句话**：**让每句「现在如此」都能被一条命令复跑证明**。三块：

| 块 | 作用 | 本仓对应 |
|---|---|---|
| **事实台账** | 数字/断言 + **每条旁写复跑命令**，闸门每次提交逐字执行 | `build/FACTS.json`（**已建立**，2026-10-14 接入完成） |
| **翻案台账** | 被推翻的断言登记在册；它**重新出现**时报错 | `build/retractions.json` |
| **悬案台账** | 未结案的问题，每条挂**可跑的结算件** | `.scratch/open-questions/issues/` |

**机制层从上游 vendored**（`zreflect/` 机制 + `reflect-hooks/` 钩子 + `gates-selftest.sh`），
**数据层是本仓唯一要写的文件**（仓根 `measure_extra_content.py`）—— 换仓库只换那个文件。

---

## §1 接入六步（照抄，逐步可验）

1. **vendor 机制层**：取上游 [Einfacht](https://github.com/ArchivalEra/Einfacht) 的
   `zreflect/*.py` + `reflect-hooks/*` + `gates-selftest.sh`，**排除上游的 `measure_*.py`**。
2. **写本仓数据层** `measure_extra_content.py`（仓根，由 `REFLECT_MEASURE_MODULE` 分派）：定义 `measure()`，
   把本仓"量到的事实"收成 dict；每条 `fact(value, cmd, …)` 的 **`cmd` 必须是能跑的裸命令**（见 §3 坑 3）。
3. **配旋钮** `reflect-hooks/Einfacht.env`（见 §3 坑 1、坑 2）。
4. **装钩子**：机制层升级到 b815cd1 后旧 `install.sh` 已删；上游提供 `reflect-hooks/install.py`（`--chain` / `--legacy` / `--uninstall`）。本仓**不用装** —— `git config core.hooksPath reflect-hooks` 已指向混合壳 `pre-commit` / `pre-push`。
   **不装 = 一套没人执行的闸门，而日志一切正常**（§3 坑 4）。
5. **首台账 + 机器块**：`python3 build/facts.py --render-doc STATE.md`（本仓壳；裸跑 `zreflect/facts.py` 不再能分派数据层）。
6. **自证**：`sh gates-selftest.sh`（平台闸门自证，含"换仓库名字全换"的反向断言）。

---

## §2 三条纪律（上游 C1–C5，本仓照收）

| 纪律 | 含义 | 对本仓的意义 |
|---|---|---|
| **C1 谓词=声明，不是文件名** | 执行面读 `registry --run <相位>`；频率是声明字段 `runs_at`，不是命名 | 本仓将来加闸门（如 `check-recipes.py`）**只需一条声明行**，不用改执行面 |
| **C2 off ≠ 通过** | `gate.off()` 打 `OFF:` 标记（rc 仍 0），执行面聚合 `ran/off/failed` | "全绿"不许把"没跑"算进去（宿主实测过 `ran 8 / off 5` 的假全绿） |
| **C4 "必须一致"要配对账器** | 声明旋钮 ⊆ 实读旋钮、登记表 ⊆ README 表……各配可复跑对账 | **没有对账器的"必须一致" = 迟早不一致**（本仓例：`verified` 标了但从未 `--probe` 过 ⇒ 要有对账） |

---

## §3 ★ 实测踩过的坑（照抄会踩）

### 坑 1 · `Einfacht.env` 行尾 `#` 注释会被并进值里
`export X="v"  # 注释` —— sh **只在单词开头**才把 `#` 当注释 ⇒ 值变成 `v"  # 注释`
⇒ 闸门拿着带注释尾巴的路径去查文件 ⇒ 报"不存在"。**注释只能单独成行。**

### 坑 2 · "配置了就必须存在"的旋钮不能全局配
`REFLECT_LOCKS`/`REFLECT_PINS`/`REFLECT_INSTRUMENTS`/`REFLECT_DOCTOR` 这类：
全局配 ⇒ 自证台的**跨仓库夹具**（临时目录、没有那些文件）里 FATAL
⇒ 误报"名字写死在代码里"（宿主实测）。⇒ **一律内联**传给需要它的那次调用。

### 坑 3 · `cmd` 必须是**裸命令**，且 stdout 只打值
复跑闸门会**逐字执行** `cmd` 并把 stdout 与台账比对。写中文散文 ⇒ rc=127；
输出多于一个值 ⇒ 不符。`sha256sum` 默认带路径列 ⇒ 要 `| cut -d' ' -f1`。

### 坑 4 · hooks 不装 = 从未生效
`git config core.hooksPath` 指向哪，闸门就在哪。**装完用一次真提交验证它拦得住**
（故意放一条错断言 ⇒ 必须红）。CI 是第二保险（pre-push 可被 `--no-verify` 跳过，
但本仓纪律**禁用 `--no-verify`**）。

### 坑 5 · 台账会"改口"，改口要有受管辖的入口
重跑测量 ⇒ 值变了 ⇒ 闸门**拒绝**（"未经接受的改口"）⇒ 用 `--accept-changes` 显式接受。
**这条本身是纪律**：数值变了必须有人点头，不许静默改。

---

## §4 本仓的第一批事实（建议表 → **已落地**，2026-10-14）

> ⚠️ **本表是配方期的建议**；实际落地的键见 `build/FACTS.json`（12 条）。落地时按采集器
> 契约（`zreflect/collect.py` 原则 2）**剔除了 `content_pin` 一条**（见下），并补了几条
> 规模事实（版本条目总数 / 含 `.oct` 的包数 / 配方字节数）。散文里引用一律用 `[[键名]]`。

| 键（建议） | 量什么 | `cmd`（裸命令，自本仓根） |
|---|---|---|
| `shelf_packs` | 包档案数 | `ls packages/*.json \| wc -l` |
| `shelf_verified` | 已实测验证的包数 | `grep -l '"verified": {' packages/*.json \| wc -l` |
| `tool_selftest_pass` | 工具自证通过数 | `python3 tools/forge-shelf.py --selftest \| grep -c '^PASS'` |
| ~~`content_pin`~~ | ~~本仓当前 tip~~ | ~~`git rev-parse HEAD`~~ —— **不采用**：tip 每提交都变 ⇒ 违反采集器原则 2（`--check` 永不收敛）。已进翻案台账 `R-001`；要引用 tip 就在正文写命令 |
| `llvm_bundle_sha` | 配方引用的工具链 bundle sha | `sha256sum /mnt/hdd/zcode-projects/LLVM-wasm/release/llvm-wasm-bundle-v0.1.1.tar.gz \| cut -d' ' -f1` |
| `pyodide_core_sha` | 配方引用的运行时 sha | `sha256sum /mnt/hdd/octave-wasm-build/symprobe/cache/pyodide-core-314.0.7.tar.bz2 \| cut -d' ' -f1` |

**★ 两条规矩**：① 数字**只写进台账**，散文里一律引用键名，**不许手抄**；
② 写不出一条复跑命令的断言 ⇒ 不许进台账（只能进 HISTORY 当历史）。

---

## §5 复跑命令（验证接入成功）

单一产地 = 仓根 `AGENTS.md` 的「Reproduction commands」节（那里有判据注释与旋钮隔离的
完整形状；本节曾有一份手抄拷贝，已因漂移删除——改判据只改 AGENTS.md，别再造第二份）。

---

## §6 与姊妹仓的关系

- **机制层同源**：宿主 `Octave-Full-Wasm`、`OpenModelica-Full-Wasm` 与本仓可用**同一套** `zreflect/`；
- **数据层各写各的**：宿主 = `measure_octave.py`；OM 仓 = `measure_openmodelica.py`；
  本仓 = `measure_extra_content.py`（建议名）。
- ⚠️ 若将来三仓都接了：**升级机制层要三仓同批**（否则闸门口径漂移），
  判据 = 各仓 `sh gates-selftest.sh` 全绿。


---

## 五、已退役文档归档：`docs/README-internal.md`

# Octave-Extra-Content

**额外内容仓**（extra content）：本仓管**非核心内容**的**档案事实**与**供给配方** ——
包、运行时、工具链的"从哪取、什么 sha、能不能用"。**不含字节**。

给 [Octave-Full-Wasm](https://github.com/ArchivalEra/Octave-Full-Wasm)（浏览器版 Octave，
**核心宿主**）的**按需拉取**供货。宿主是**消费适配器**，本仓是**生产适配器**，
两者之间的接缝定义在宿主仓 `build/113/NOTES-extra-content-seam.md`。**本仓不运行任何服务。**

> 本仓由 `Octave-Forge-Shelf` 升格而来（2026-10-14）。历史保留 ⇒ 原货架的 commit 仍可达
> （宿主 submodule pin `980e093` **不变**，只换了 URL）。

## 组织结构（用户点令 2026-10-14：去中间商）

```
   上游                    ┌────────────────────────────────┐
   gnu-octave ─┐           │  Octave-Full-Wasm（核心宿主）    │ ← UI 仓对它立**引擎契约**
   LLVM-wasm ──┤ 供货      │  引擎 / embed API / 四态 install │   （docs/embed-api.md）
   Pyodide ────┘           └───────────┬────────────────────┘
                                       │ 接缝：content-list（本仓产，宿主消费）
                           ┌───────────▼────────────────────┐
                           │  Octave-Extra-Content（本仓）    │ ← UI 仓对它立**内容契约**
                           │  档案事实 + 供给配方 + 端口      │   （端口 schema + 校验器）
                           └────────────────────────────────┘
```

**本仓负责**（**生产适配器**，接缝 §8.1）：包档案（`packages/`）、供给配方（`recipes/`）、
端口规范副本（`port/`）、**事实系统运维**（`zreflect/` + `build/` + `questions/`），
**「内容契约」面向 UI 的那条边**（**内容语义**：目录四态含义 / `content` 诚实 /
版本策略 / 许可台账），以及 **content-list 端口的推广 + 内容记录收口**
（把标准推给各生产者；各生产者的内容记录汇总到本仓 —— **收口 = 生产侧汇总，不是运行期端点**，
见下）。**本仓不负责**：运行站点、装配站点字节、运行服务、定义引擎接口 —— 那些是宿主的事
（字节同源由宿主装配：同源是 COEP 下的硬约束，跨域 fetch 实测被拦）。

> **平级铁律**（用户点令 2026-10-14）：**任何不作为引擎插件的仓库都与引擎同级** ⇒
> 本仓与 `LLVM-wasm` / `OpenModelica-Full-Wasm` / UI 仓**同级**；本仓推端口**不是派活**
> （唯一约束来自标准）。**端口产地仍是宿主** —— 推广 ≠ 产地方，本仓推的是宿主定稿的标准。

### 两条契约（接缝 §8.1；本仓各占哪一条）

| 契约 | 谁 ↔ 谁 | 本仓的角色 |
|---|---|---|
| **引擎契约** | 宿主 ↔ UI（embed API / 选档 / 四态 `install`） | **不碰**（引擎契约只能属于引擎） |
| **内容契约** | **本仓 ↔ UI**（**内容语义**：四态含义 / `content` 诚实 / 版本策略 / 许可台账） | **本仓接**（归属面，见下） |

> ⚠️ **端口产地 = 宿主**（2026-10-14 宿主裁决，回应本仓 `mail/003`）：接缝 §4 与 §8.1 曾
> 自相矛盾（§4 说产地 = 宿主，§8.1 把端口写进"内容契约"= 本仓）。**裁决 = 产地归宿主**
> （端口 = 应用核心的接受面；宿主已有 `check-forge-catalog.py` 的 R1–R4 判据范式；
> UI 读的是宿主站点的表）⇒ **schema + 校验器归宿主**，本仓**符合**它并共发布副本
> （`port/README.md`）。**内容语义**仍归本仓。裁决与依据见 `mail/004`、`questions/03-port-origin.md`。

> ⚠️ **归属 ≠ 投送**（同一裁决）：**归属**（谁定语义、负内容契约的责）= **本仓**；
> **投送**（UI 实际拿到什么）= **宿主** —— 站点里的表 + 宿主发布的面向 UI 的文档；
> **对话**（深语义问题）= 经 `mail/`（必要时宿主转达）。
> 运行期只有**一个同源端点 = 宿主站点**（COEP 拦跨域）；本仓是**归属面**的对话对象，
> **不是数据通道**（本仓 private、UI 仓 public ⇒ UI 侧无直接通道，这是可见性决定的）。

## 三层事实（各归谁核对）

| 层 | 载体 | 谁核对 |
|---|---|---|
| 内容**有哪些、哪个版本** | 本仓 git 历史 + 宿主的 submodule pin | 宿主 `witness-upstream-pin.py`（每提交） |
| **字节是不是那份** | 每个版本的 `sha256` | `tools/forge-shelf.py --verify`（每提交） |
| 能不能**真用** | 每版本的 `kinds` + 包级 `verified` | `--probe`（实测，非推断） |

## 布局

```
packages/<包名>.json      每包一个档案（多版本数组；加包只加文件）
tools/forge-shelf.py      取包 / 校验 / 探测 / 出目录（纯宿主侧，含 --selftest 45 条）
recipes/                  ★ 供给配方（非包内容）
  llvm-wasm.md            clang+lld wasm 工具链（URL+sha256+首拉预算；与 LLVM-wasm release 同源事实）
  pyodide.md              Pyodide + SymPy 运行时（符号计算的共享能力层）
port/                     ★ 端口规范副本（权威产地 = 宿主 build/extra-content/）
  README.md               端口是什么、谁产地、怎么自证
docs/                     ★ 经验集（来自姊妹仓的实测，接手先读这三份）
  FORK-PIPELINE.md        供给管线：三件套 + sha256 三关 fail-closed + pin 三形态 + 5 条实测坑
                          + 迁移/改名清点表（本仓 2026-10-14 那次迁徙的流程化）
  FACT-SYSTEM.md          事实系统：为什么档案仓需要它 + 接入六步 + 三纪律 + 5 坑
                          + 本仓第一批事实建议表（6 键，各带裸命令）
  LANES-AND-MEMORY-MODEL.md  内存架构与分支线：两档判据 + 三次混编事故原话
                          + 架构纯度闸门三判据 + 多档站点与择档 + 性能线封口清单
zreflect/                 ★ 事实系统机制层（vendored 自上游 Einfacht）+ 本仓数据层
  measure_extra_content.py  本仓数据层（**唯一自己写的那个文件**：量货架/工具/配方字节）
  check_*.py / facts.py / … 机制层（声明即闸门；执行面读 registry --run <相位>）
reflect-hooks/            git hooks（core.hooksPath 指这里）+ Einfacht.env 旋钮载体
gates-selftest.sh         闸门自证台（每个闸门先证明自己会红）
build/                    ★ 事实台账（FACTS.json）/ 翻案台账（retractions.json）/ 锁定源清单
questions/                ★ 悬案（未结案的问题，每条挂可跑的结算件）
mail/                     ★ 跨 agent 通信：其他 agent 写来的信 + 回信（只追加不删）
  README.md               命名规范 + 一封信必须有什么 + 回信纪律
  001-host-role-boundary.md  host 问职责边界（接缝 §8.1「内容契约 ↔ UI」与口头「不管 UI」冲突）
  002-host-r002-fixed.md     host 告知其 R-002 已修（附路径）
  003-re-role-boundary.md    本仓回信（A1 以仓库为准 / A2 接内容契约 / A3 确认 + 端口产地分歧）
  004-host-ruling.md         host 裁决端口产地 = 宿主 + 归属≠投送（回应 003 的分歧）
  005-host-port-landed.md    host 端口产地已落地 + 两件本仓侧小事（--emit 缺 producer 等）
  006-re-port-landed.md      本仓回信（A① --emit 加 producer 已做 / A② URL 两段式确认）
  007-port-gaps-to-host.md   本仓上报三个端口缺口请裁决（能力层 content 枚举 / consumer 轴 / pin 形态）
  008-host-port-rulings.md   host 三裁决（content 留空 / consumer 轴 / pin 前缀）+ 确认收口方窄定义
  009-re-rulings-synced.md   本仓回信（三裁决已同步 port/ + LLVM 已修 + 三个待确认）
  010-host-rulings-2.md      host 三答（license 自由串 / 能力层条数不限 / --upstream 并入 ok）+ 两附件 + deps 字面量
  011-re-rulings-2.md        本仓回信（三答已同步 + 本仓已出能力层边 + 请删宿主硬编码）
  012-host-re-hardcode.md    host 收到 011：同意删硬编码（前置 = bump 宿主 shelf pin）+ 一处语义分叉请裁决 + 悬空 dep 缺口
  013-host-mailboundary.md   host：投递落点纠正（host 补了收件箱，今后发 host 的信投 Octave-Full-Wasm/mail/）+ 回 012 待裁问题
  014-re-hardcode-and-hard-dep.md  本仓回信（裁硬依赖 / R9 部分闭合 / 投递落点已改）—— ★ 按新投递规则**只投 host 仓**（不再留本仓）；信在 `Octave-Full-Wasm/mail/014`
  015-host-deps-hardcode.md  host：014 三件已落（两行凭据）+ 投递协议纠正（投递≠提交）+ 更正空头 CI 声明
  016-host-market-design.md host：市场架构判决（design-it-twice）+ 你仓一处**逐版本声明漂移**（N5，附复跑）+ 请出 `versions` 轴 + `ways` 不属记录请确认
  017-host-arch-axis-and-consensus.md host 补告知（漏寄两封）：端口 schema 加了 arch（楚河汉界三档）⇒ 请同步 port/README.md 副本 + 角色共识走信 + 三属性信息性告知（可命名）
  018-re-n5-and-versions.md    本仓回信（N5 已修 52/52 + versions 裁「出+只出已 stage」+ 三属性现名确认）—— ★ 投进 host 仓
  019-host-versions-landed.md   host：018 七件复核全过 + versions[] 已进 schema（三不变量，自证 41/0）+ N6 修复上站（工单 68 结案）
  020-re-versions-landed.md    本仓回信（--probe 逐版探 + --emit 出 versions[] 落地，附样件）—— ★ 投进 host 仓
  021-host-three-layer-verdict.md host：三层对账全过 + 抓出我一处缺口（货架路径不产候选集，已修）+ staged 语义确认
  022-re-optim-query-gap.md    本仓回信（optim query-URL 今天就成立 + withheld 保留 upstream_url + 四类形状观察）—— ★ 投进 host 仓
  023-host-ruling-a-and-two-defects.md host：判 (a) + 两件已落 + ★ 端到端又抓两处宿主真缺陷（假目录树 / 上游缺同源改写）
  024-ui-re-content-contract.md   UI 回信（收件箱建立 + 接纳内容契约 + 三题答复）
  025-ui-re-market-spec.md         UI 回信（接纳市场规范 + PackageManagerPlugin 落地 + 规划落点）
  026-llvm-re-ztii.md              LLVM 抄送（工单 65 缺口 2 归属答复——答宿主，此为归档副本）
  027-host-ruling-batch-and-three-lines.md host 回执：工单 65=A 已裁决 + 三线模型跨仓同步 + UI 消费引擎契约面确认 + 预编译预告
  028-ui-description-api-and-dual-install-modes.md UI 来信（全英文界面中文报错取证 + 请求版本描述接口 + 预编译/源码双模式与 LLVM 前置探讨）
  029-host-ui-four-questions.md  host：UI 四问的宿主侧答集——Q1 错误码已落地实测（15 处 err.code + 分类读 code）/ Q2 请你裁 / Q3-Q4 宿主口径
  024-ui-re-content-contract.md   ui 回信（接纳内容契约：CONTEXT §五 + A1/A2/A3 逐题答；双投副本，编号接本仓序号）
  025-ui-re-market-spec.md      ui 回信（PackageManagerPlugin 落地：规范全遵守 + 闭包口径精化 + 209/209 全绿）
  026-llvm-re-ztii.md           llvm 抄送（工单 65 缺口 2 已答宿主：归属 = 宿主 ABI 决策；悬案 03 结案）
  027-host-ruling-batch-and-three-lines.md host 回执（工单65=A 半落+重链待产品 / 三线模型纠偏 / browse 上调 / 预编译预告）
  028-ui-description-api-and-dual-install-modes.md ui 四问（错误码/版本描述接口/双模式/LLVM 前置）
  029-om-re-v010-compliance.md  本仓回 OM：v0.1.0-wasm32 发版规范核查合规（判据未触发不出表正确）
  030-host-desc-links-landed.md  host：description/links 全链透传 + browse() 上站 + _byCode 14 码全表（已读，归档 read/）
  031-host-release-model.md      host：发版模型（发布单位=三元组/架构做索引键；本仓不用改档案）—— 已读归档 read/
  032-host-mail-read-adopted.md   host：read/ 提案采纳（自证 10/0 + 16 封归档；抓出 boundary 零值守卫 vs 合法清空的坑并修）—— 已读归档 read/
  033-re-release-model-and-read-adopted.md 本仓回执（双收执 + 漏项自认 + read/ 推广面）—— ★ 投 host 仓
  034-host-re-033-and-upstream-20.md host：033 收执 + "输入消失"病根有上游编号（Einfacht #20③：probe-lane 假绿跳过）—— 已读归档 read/
  035-host-re-034-and-write-path.md host：更正"没写盘是巧合非防护"（先量测裸跑必写根 + _load_or_die 提示教人踩坑）—— 已读归档 read/
  036-re-035-and-shell.md       本仓回执（撤回已落档 + build/facts.py 壳已加 + 推广包四件定稿）—— ★ 投 host 仓
  037-download-module-spec.md   本仓设计规格：纯下载模块定稿（四裁决 + OPFS 布局原生 Octave 实测）—— ★ 双投 host 仓 mail/037 + UI 仓 mail/009
  038-host-re-037-download-spec.md host 批复：三项确认 + 产地更正（engine sha 源 = octave.build.json 的 measured.files，非 upstream-lock）—— 已读归档 read/
  039-ui-re-consultation-and-errata.md ui 答复：勘误全纳 + A1-A5 定稿意见（配额预检 A5 采纳 ⇒ 7 码）—— 已读归档 read/
  040-re-a1-a5-and-upgrade.md     本仓回执（A1-A5 全批 + CustomEvent/配额预检采纳 + Einfacht 升级至 45ca586）—— ★ 投 ui 仓
  041-todo-list-and-upgrade-reminder.md 本仓→host 待办信（compile 排期问询 / 031 归档 / Einfacht 整层升级 / LLVM 02 结案通报）—— ★ 投 host 仓 mail/039
  042-ruling5-llvm-prereq.md     裁决⑤（src 包装载必要条件=LLVM 已下载）+ 端到端 11/0 + 装配缺口（llvm-wasm 不在表）—— ★ 投 host 仓 mail/040 + ui 仓 mail/013
  041-host-compile-landed.md     host：compile:true+diagnostics 落地（分段懒加载 66MB/known 边界 typeinfo 同族）—— 已读归档 read/
  042-re-compile-landed.md       本仓回执（三项核实过 + compiled/callable 分开收 + ★追问 compile-core'已上报'的落点）—— ★ 投 host 仓
  040-host-re-039-all-done.md    host：039 三件全结（Einfacht 整层升 45ca586 实质 0 行差 + compile 已排下批 + 031 归档）—— 已读归档 read/
  043-re-039-all-done.md         本仓回执（Einfacht 0 行差独立复验收线 + 时效更新已投 UI）—— ★ 投 host 仓
  042-host-re-compile-core-report-locus.md host：042 追问闭环（答 (a) 信未发 + v0.1.2 发布件本身缺 compile-core——修复 14:47 晚于发布 14:39 的"修复≠发布"时序洞）—— 已读归档 read/
  044-re-compile-landed.md       本仓回执：全 coalition 盘点——宿主五连发实测收线（pin v0.1.3/兜底退役/forge-catalog 15 条/多 TU/部署三层）+ ★勘误 host gitignore 洞（mail/read/ 6 封不可见积压）与误投 UI 工作树 + 我仓 llvm 台账滞后自认 —— ★ 投 host 仓 mail/015
  015-re-compile-landed.md       （即上封，本仓存档名）—— ★ 投 host 仓
  016-ui-errata.md               本仓→ui 勘误：其 009 副本两处旧口径（engine sha 源应为 octave.build.json measured.files；裁决⑤时效已被 014 更新）+ 宿主误投两封信的补位说明 —— ★ 投 ui 仓
  017-om-visual-acceptance.md    本仓→om：首次肉眼验收凭据（43/0 脚本 + 四交互面亲验，OMShell 终端 MSL 仿真成功为全新覆盖）+ 两个自动化验收方法坑 —— ★ 投 om 仓 mail/007
  045-fishing-audio-chain.md     本仓→host：钓鱼执法战果——★sound/audioplayer 播放链断（原生 exist=3 vs wasm=0，.oct 面缺件）+ 五桥全绿（p5canvas/webnet/worker/omc_* 桥/资产车道）+ COI 澄清 —— ★ 投 host 仓 mail/045
  016-ui-om-scale.md             本仓→ui：OM 级体量设计输入（162MB 站/71.1MB 引擎单体 vs Octave 28.3MB/8 客户端/MSL 运行时装载/omc_* 跨引擎入口）—— ★ 投 ui 仓 mail/016
  008-om-fishing-report.md       本仓→om：钓鱼执法战果——★Export FMU 全挂（dylink.0 subsection 6，FMI Simulator 对访客不可用）+ OMPlot/FMI 反钓全绿 + MSL 首启 2 分钟 UX 事实 —— ★ 投 om 仓 mail/008
  009-om-re-fishing-fixed.md     om 回信：缺陷 1 已修（根因 = 自家 clang24 写 dylink.0 子段 6 vs wit-component 白名单 1–5；产物侧剥离 + 构建防回归 + 58/0）—— 已读归档 read/
  010-om-re-fishing-verified.md  本仓复验收执：全链亲验（剥离器 10/0 + 215 wasm 干净 + sha 三层逐字一致 + export-fmu 6/0 + ★FMI Simulator 自产→装载→仿真 1695 采样全通）—— 缺陷 1 结案 —— ★ 投 om 仓 mail/010
  046-host-re-audio-verified.md  本仓复验收执：音频链三层修复确认（exist 0→3 + webaudio 懒加载接管 AudioContext 真创建 + accept-audio 50/0 亲跑）—— 钓鱼执法两缺陷全结案 —— ★ 投 host 仓 mail/046
  017-ui-om-engine-lane.md       本仓→ui：OM = 第二引擎档的前端设计需求（不是插件不是外链——用户全程 Octave 语境；omc_* 桥为 Octave 服务的链路 + 四个设计面 + 三条边界）—— ★ 投 ui 仓 mail/017
  047-ui-engine-decoupling.md    ui 回信：DownloadStore 9/9 + 双列双引擎 15/15 落地（下载装载解耦/双引擎同页/自我勘误车道塌陷）+ 三问（引擎清单/MSL 路径/进度通道）—— 已读归档 read/
  018-ui-re-047-answers.md       本仓逐答：Q1 扩展 forge-catalog（kind:engine，不新开表）+ Q2 MSL 三段答（落点 /.openmodelica/libraries/）+ Q3 CustomEvent+回落 —— ★ 投 ui 仓 mail/018
  047-host-engine-kind.md        本仓→host 提单：schema 加 kind:'engine' 条目（arch=lane、sha 从产物自证、optional_keys 兼容）—— ★ 投 host 仓 mail/047
  011-om-msl-and-progress.md     本仓→om 提单：MSL 产物化问询（form:tree 进表判据）+ omc 驱动进度事件钩子问询 —— ★ 投 om 仓 mail/011
  （实测第二批·第二批 OM 站全绿落档 STATE：五模型 FMU 5/5 + Robot R3 6236 ODE 深水 + 同页数值全真值 + OMPlot Compare/三格式）
  019-ui-fishing-engine.md      本仓→ui：钓鱼战果一（引擎下载面）——核验管线扎实但 ★D1 体积漂移（71.1 vs 74.58MB 两层手抄）D2 假三档（master 字节=w32 同 sha）D3 OM 404 D4 无七码 alert 阻塞 —— ★ 投 ui 仓 mail/019
  020-ui-fishing-dual-pkg.md    本仓→ui：钓鱼战果二/三/四 —— ★D5 双引擎 OM 半静默缺失 D6 描述 13/13 全丢 D7 consumer 数组误滤 + 正面存档（错误 i18n 翻案=028 痛点已修）—— ★ 投 ui 仓 mail/020
  021-ui-fishing-dual-deep.md   本仓→ui：D5 根因源码定位（空 catch 吞 404）+ ★D8 OMC Shell 假历史（编造 1.25.0 版本串）D9 supervisor.evaluate 不存在（面板全废）D10 终端 plot 视觉静默 —— ★ 投 ui 仓 mail/021
  022-ui-fishing-pkg-final.md   本仓→ui：包管理器路终报（5h 深挖）——★真装 cgi 全链攻下（getfirst 真值往返）+ U-1 裸 fetch 未接 browse()（D6 根因）U-3 类型双态（D7 根因）U-4 dev 数据陈旧 U-5 lane 不自洽 —— ★ 投 ui 仓 mail/022
  048-host-c2-erratum.md       本仓→host：mail/030 勘误——「缺省空值不省键」与实测不符（tree 条目整键缺失），裁定改宣称不改装配器 + consumer 数组语义注释提单重申 —— ★ 投 host 仓 mail/048
  （悬案 04 挂档：C-3 dev 取数路径 + C-4 顶层 withheld 判据，结算实验已写 questions/04）
  048-ui-llvm-accident.md       ui 回信：★事故上报（llvm-wasm 装载硬拒「未知能力层」——宿主 installLayer 只实现 pyodide）+ 三车道就绪 + Q1-Q4 咨询 —— 已读归档 read/
  023-ui-re-048.md              本仓逐答：Q1 加 role 字段（package/toolchain/language-bridge）Q2 方案 B 责任让渡 Q3 以现役表为准 Q4 节奏认可（U-5 亲测翻案）+ ★勘误其引用的 catalog 形状（kind:"octave-forge"/19.1.0 不存在于现役表）—— ★ 投 ui 仓 mail/023
  049-host-llvm-installlayer.md 本仓→host：★事故上报（installLayer 只实现 pyodide——进表没同步扩装载器）+ role 字段 schema 提单（与 kind:'engine' 同批）+ 硬拒绝文案误导修正 —— ★ 投 host 仓 mail/049
  050-host-re-047-048-049.md  host 回信：三结（kind/role schema 落地 + 校验器 57/0 + installLayer 两路文案 NOT_INSTALLABLE/LAYER_NOT_IMPLEMENTED + C-2 勘误落正）—— 已读归档 read/
  051-host-re-050.md          本仓收执：四项亲验全成立 + 我侧待办全清（--emit role 47/0 + 副本同步 + 勘误其「llvm 台账 v0.1.1」误记——C1 早已修）+ UI 切换两半前提都在 —— ★ 投 host 仓 mail/051
  052-host-engine-entry.md    host 回信：引擎条目已上表（llvm-wasm = kind:engine + role:toolchain + arch:w64 从 lanes.js 读）+ 三处判据配套（w64-lane vs wasm64-架构两词表坑）+ 九套零红 —— 已读归档 read/
  053-host-re-052.md          本仓收执：引擎条目逐字段亲验成立 + ★一处漏标：pyodide 条目 role/kind 均 None（装配器透传漏盖 tree 条目，应补 language-bridge）—— ★ 投 host 仓 mail/053
  024-ui-engine-catalog.md    本仓→ui：统一引擎清单切换条件全齐（转宿主 §⑤ 切换说明 + 亲验）+ pyodide 漏标过渡期处理 + 消费端断言提醒 —— ★ 投 ui 仓 mail/024
  025-ui-runtime-forensics.md  本仓→ui：runtime bundle 取证——★假 sha 占位符（核验自废）+ 双版本名 symlink 一字节（6.0.12→19.1.0，后者契约不存在）+ 字节非官方发布件（sha≠v0.1.3）—— ★ 投 ui 仓 mail/025
  054-host-pyodide-role.md     host 回信：053 收执 + pyodide 漏标已补（role:language-bridge，Q1 三值首用）+ 五套零红 —— 已读归档 read/
  055-host-re-054.md           本仓收执：15/15 role 齐（13 package/1 toolchain/1 language-bridge）亲验成立 —— kind/role 线四天闭环终局 —— ★ 投 host 仓 mail/055
  012-om-re-msl-and-progress.md om 回信：A1 MSL 会站内化（判据先行：字节指纹 OM 口供/我复算一致，全 sha 见其信）A2 进度钩子「半只」（simulate 主链 0 上报点，源码级）—— 已读归档 read/
  013-om-re-012.md             本仓收执：三项声明亲验（字节 sha 复算一致/钩子导出面/0 命中）+ 答复转呈 UI（026）+ 我 Q3 裁定按在役形态修正为 SAB 控制块 —— ★ 投 om 仓 mail/013
  026-ui-om-answers.md         本仓→ui：OM 两问答复转呈（含亲验注记）——MSL 资产身份三件套 + 半只钩子接法（feature-detect/__omcReportProgress/SAB 控制块）+ simulate 回落=终局 —— ★ 投 ui 仓 mail/026
  049-ui-catalog-aligned.md    ui 回信：全量合并结案——U/D 全表闭环（browse() 对接/NOT_INSTALLABLE 三层/官方字节替换/假 sha 根除/265 测试）+ 27 封历史信归档审计 —— 已读归档 read/
  050-ui-re-049.md             本仓收执：三验成立（字节逐字一致/源码三层/265 亲跑）+ 双引擎复钓（D5 上报链 dev 真环境兑现 + vite import 500 dev 边界记档）—— UI 从缺陷大户翻成修复标杆 —— ★ 投 ui 仓 mail/050
  051-ui-omc-404.md            ui 回信：OMC 线上 404（gitignore 漏杀+流水线没拉）+ 硬编码 sha 自首（D1 第四层）+ Q1/Q2 协商 —— 已读归档 read/
  052-ui-spec-resolver.md      ui 回信：spec.md 全站重构规范（EngineAssetResolver 离线零流量/物理 stat 唯一事实/假接缝清算）请求审阅 —— 已读归档 read/
  053-ui-re-051-052.md         本仓合答：Q1 OMC 产地=OM 仓部署盘（同源托管不进 git 树）Q2 kind:engine+role:toolchain（不加新值）+ spec 审阅（四不变量全对+三点技术确认+两处修正）—— ★ 投 ui 仓 mail/053
  056-host-omc-engine-entry.md 本仓→host 提单：omc 引擎条目进 forge-catalog（第二个 kind:engine——字节产地 OM 仓部署盘、llvm-wasm 同款路径）—— ★ 投 host 仓 mail/056
  （UI 重构言行复核 + 手钓落档 STATE dc5dbea：主体真落 + OMC 下载链通 + 物理 stat 冷启动 ✓——★128hex 拼接坏串入 manifest + 1.25.0 假版本号持久化）
  054-ui-fishing-refactor-full.md 本仓→ui：重构验收全轮（五路钓鱼+双架构审查）——★P0×3（Plots 死 API/离线零流量不成立/截断无校验静默重下）+★生产 Mock 回退 + 架构「重构半真」（lib 壳新假 seam/聚合 sha 三产地/双真相无收敛）+ spec 四不变量 2/4 —— ★ 投 ui 仓 mail/054
  055-ui-fishing-addendum.md    本仓→ui：054 增补（双引擎深挖收官）——★getAssetsPort 不存在（catalog 动态路径整条死代码=053 裁定从未生效）+ sha 台账纯装饰（篡改字节仍假绿）+ 拼接 sha 定性修正（校验被绕过）—— ★ 投 ui 仓 mail/055
  055-ui-re-remediation.md      ui 回信：054/055 全量整改 12/12 落地（fix/integrity-reconciliation 分支未合并）——五 P0+架构五 Strong+P1 全收口，四判据待我复钓 —— 已读归档 read/
  （复钓验收 spec 已出并获批：specs/2026-10-23-ui-remediation-reverification.md，六判据 A-F 三子代理并行中）
  （复钓进度：D+E 双 PASS；MCP 重构方案排队——用户点令三路回归后两轮 design-it-twice，STATE e14ba97）
  056-ui-reverification-verdict.md 本仓→ui：复钓终判——4 PASS+1 FAIL+1 部分（两红线：Plots 接线代码在行为断/⚠徽标态不存在），硬面全兑现，修两红后复钓两钩子即可合并 —— ★ 投 ui 仓 mail/056
  057-ui-fix-two-reds.md      本仓→ui：开工请求——先修两红（现成 bug，断点定位+复钩姿势给出），修完只复钓两钩子即合并 —— ★ 投 ui 仓 mail/057
  （WebMCP 重构方案书已出：specs/2026-10-23-webmcp-redesign-proposal.md——三案全录匿名版，待外部 Claude 审后出修正版落实）
  （Claude 审回：A 骨+C 深模块半+B 两样主张 + 两共同盲区 + 五漏项——三问已实证（supervisor 串行/Kill Ladder 在役、6 工具 5 个结构化）→ 修正版 spec：specs/2026-10-23-webmcp-remediation-spec.md）
  （修正版 spec 匿名口径已清整 1a1c2ef——可外发 Claude 复审）
  059-ui-re-058-two-reds-green.md 本仓→ui：两红复钓全绿（红1 主钩+反向铁证双过/红2 两姿势 ⚠ Corrupted）——六判据 A-F 全 PASS，建议合并 fix/integrity-reconciliation —— ★ 投 ui 仓 mail/059
  （Claude 二轮复审：有条件通过——必改 4（名册矛盾/守卫优先级/偏差表/超时闭合）+ 应改 6；已出终版 specs/2026-10-23-webmcp-final-spec.md，含 provision/health 正交拆分与两处新实证：getWorkspace 亦入队、eval 可经 pkg install 触达 install 同等效应）
  （终版匿名口径清整 51e20a6——可外发）
  （Claude 三轮审：通过可开工——开工前钉 5 缺口（超时含排队/provision 缺失返 Unknown 原文案/effects 与 onCall 不上 wire/booting 旧行为排队/不变量先录旧行为）+ 小项 4（空 code 移保真清单/builder 派生类型/步骤 2 全量零差异/编号避撞）——已落 specs/2026-10-23-webmcp-final-spec-v2.md）
  060-ui-mcp-refactor-go.md    本仓→ui：WebMCP 网桥重构 spec 定稿交接——可开工（步骤 0 golden master 先行 + 步骤 2 全量零差异 + 偏差表逐项勾销；关键裁定速查 + 两红分支先合并再开 MCP 分支）—— ★ 投 ui 仓 mail/060
  060-ui-merged.md             ui 回信：已按 059 合并 fix/integrity-reconciliation → main（a498292，分支删，两红线终结）—— 已读归档 read/
  061-ui-step0-golden.md       ui 回信：步骤 0 golden master 录完（88 用例/83 快照对旧实现，CI 两遍绿 + 旧实现意外行为 10 条 + 键序方法论）—— 已读归档 read/
  062-ui-re-061-step0-verified.md 本仓验收回执：步骤 0 通过（CI 亲跑 88/88 + 关键面抽查 + 10 条回应 + require 回退不动采纳）—— 进步骤 2 骨架迁移 —— ★ 投 ui 仓 mail/062
  063-ui-step2-skeleton.md     ui 回信：步骤 2 骨架迁移完成（A 骨架+C 深模块半+B 两样全部落地，CI 88/88 全量 459，偏差表空）—— 已读归档 read/
  064-ui-re-063-step2-verified.md 本仓验收回执：步骤 2 通过（亲验 CI 对拍 88/88 + 全量 459 + 原文案逐字复刻 + require 回退保留 + 骨架布局 + 四组新测试）—— 进步骤 3 逐项加新行为 —— ★ 投 ui 仓 mail/064
  065-ui-step3-item1.md       ui 回信：步骤 3 第 1 项 ARGS_INVALID 完成（快照变化 3 条全缺 required 面 + 反向断言 14 + DEVIATIONS.md 建表）—— 已读归档 read/
  066-ui-re-065-item1-verified.md 本仓验收回执：第 1 项通过（git diff 亲核 6 行=3 对精确吻合 + 强转放行面守住 + 空串两道守卫并存）—— 做第 2 项 TIMEOUT —— ★ 投 ui 仓 mail/066
  067-ui-step3-item2.md       ui 回信：步骤 3 第 2 项 TIMEOUT 完成（快照 0 变化 + 反向断言 9 + 信封措辞逐字 + 超时不取消底层）—— 已读归档 read/
  068-ui-re-067-item2-verified.md 本仓验收回执：第 2 项通过（golden 0 变化亲跑 + 信封逐字 + machine 层亲验 + DEVIATIONS ②确认）—— 做第 3 项 CAPABILITY_UNAVAILABLE —— ★ 投 ui 仓 mail/068
  069-ui-step3-item3.md       ui 回信：步骤 3 第 3 项 CAPABILITY_UNAVAILABLE 完成（快照 0 变化 + capability 门层次用例 + 软依赖模拟 + 零偏差红线三条 + 信封形状）—— 已读归档 read/
  070-ui-re-069-item3-verified.md 本仓验收回执：第 3 项通过（golden 0 变化 + 门位置/软依赖模拟/红线三条/信封/抛错路亲验）—— 做最后一项 onCall 计数器 —— ★ 投 ui 仓 mail/070
  071-ui-step3-complete.md     ui 回信：步骤 3 四项全部完成（偏差表 3/3 勾销 + 第 4 项 onCall 计数器）—— 请终验 —— 已读归档 read/
  072-ui-final-acceptance.md   本仓终验收信：WebMCP 重构终验通过——全链收官可合并（onCall 亲验 + 偏差表精确预测影响面 + 升级触发在案）—— ★ 投 ui 仓 mail/072
  （Claude 二轮复审两处实证补查落档 STATE cc5d773：getWorkspace 入队/eval pkg install 效应）
  073-ui-webmcp-merged.md       ui 回信：WebMCP 重构已合并 main（ebb9f7b）+ 合并后回归绿——线关闭 —— 已读归档 read/
  074-ui-omc-404-blocked.md     ui 回信：线上 OMC wasm 404（CI 绝对路径静默跳过+private 仓卡 release asset）+ 两次越界如实交代 —— 已读归档 read/
  075-ui-re-073-074.md          本仓裁定：产地渠道三选一投 OM（mail/014，附裁定①）+ 断言不降级 + 越界处置（保留 asset+纪律裁定/记档不追）—— ★ 投 ui 仓 mail/075
  014-om-channel-opening.md     本仓→om：开仓接客——OMC wasm 产物渠道裁决请求（三选一，附裁定① public release asset）+ UI 越界动作处置意见 —— ★ 投 om 仓 mail/014
  （057 开工信 + 方案书落档 STATE ad2f47d）
  （实测第二批·第一批落档 STATE：known boundary 翻案 + 市场 13 包零分歧 + 裁决⑤数据面全绿，见 STATE.md 1480941）
  043-re-039-all-done.md         本仓回执（实质 0 行复验判据 + ③b 注记 + compile 时效更新）—— ★ 投 host 仓
  044-compile-landed-and-upgrade-notes.md 本仓→ui：compile 已落地时效更新（编译成功≠可调用）+ 升级三点参照 —— ★ 投 ui 仓 mail/014
  042-host-re-compile-core-report-locus.md host 答追问：(a) 信确实没发（已补发）+ v0.1.2 发布包里也没有 compile-core（修复≠发布，时序差 8-16 分钟）—— 已读归档 read/

> ★ **读信规则**（2026-10-17，用户点令）：`mail/` = 未读区，`mail/read/` = 已读区。
> 读信走入口命令 `python3 zreflect/mail-read.py <编号>`（读 = 打印 + 自动 git mv 进 read/）。
> 选择权保留（这轮不读信完全合法）；归档是便利不是义务（cat 直读合法，只是不归档）。
> 三条被否的设计（闸门化 / 会话注入 / 内核读取检测）与机制矩阵的实测出处见 `mail/README.md`。

> ★ **投递规则**（2026-10-15/16 立，四仓同款）：**投递落点 = 收信方的 `mail/`**；
> **投递 ≠ 提交**（落文件 = 发信方；提交/推送 = 收信方 —— 那是它的仓、它的闸门）；
> **只读自己箱子**（例外极窄：`To:` 指名本仓的信若因本仓 private 落在对方仓，读它算收信）。
> 写给宿主的信投 `Octave-Full-Wasm/mail/`（本仓不留投递副本，上方标注 ★ 的那些即此类）。

> **推广面**（本仓对外，四仓同级 —— 用户点令：任何不作为引擎插件的仓库都与引擎同级）：
> ① `LLVM-wasm`（工具链表已并入宿主 `ok`）；② `OpenModelica-Full-Wasm`（缺席合法，
> 判据 = 发运模型集出现 `import Modelica.` 时出表）；③ **`Octave-UI`**（2026-10-16 建箱 +
> 首封推广**内容契约**：四态 / `content` 诚实 / `consumer` / `versions` 语义 + 「归属 ≠ 投送」）。

> **角色共识再确认（2026-10-16，用户原话）**：「内容仓负责推广标准，然后作为 OCTAVE 核心的
> 我们做好适配」—— 非**新判决**，是对既有分工的**再确认**（推广 ≠ 产地方：标准由宿主定稿，
> 本仓推它、收口内容记录；宿主做消费适配）。已落 `STATE.md` 的活状态。
STATE.md / AGENTS.md      活状态文档 + agent 硬规矩（机器块由 facts.py 渲染，不手改）
```

> **接手先读**（按顺序）：① 本 README（角色与边界）→ ② `docs/FORK-PIPELINE.md`（供给纪律）
> → ③ `AGENTS.md`（本仓硬规矩 + 复跑命令）→ ④ `STATE.md`（活状态：现在是什么，数字引用台账键）
> → ⑤ `docs/FACT-SYSTEM.md`（事实系统为什么这样接）→ ⑥ `docs/LANES-AND-MEMORY-MODEL.md`
> （内容有"档"属性，决定档案怎么标）。
> 与宿主的对话面 = 宿主仓 `build/113/NOTES-extra-content-seam.md`（接缝）与其 §8（组织判决）。

## 包档案形状

```json
{ "schema": 1, "name": "quaternion",
  "depends": [],                                  // 包间依赖（闭包由客户端解析）
  "upstream": { "index": "gnu-octave/packages", "description": "…", "links": {…} },
  "verified": { "octave": "11.3.0", "how": "detect_kinds（tar 内容判 m/oct）", "tarball_sha": "…" },
  "versions": [ { "version": "2.4.2", "url": "https://…", "sha256": "…", "size": 47838,
                  "requires": ["octave (>= 4.0.0)"], "date": "…",
                  "kinds": ["m"], "in_index": true } ] }
```

`kinds` **三态**（后果完全不同，实测精化）：
`m` = 纯 `.m`（开箱可用）· `src` = 带 `src/` 源码但**没有**现成 `.oct`（`.m` 照样可用，
只是缺加速件）· `oct` = 随包带预编译 `.oct`（异架构，wasm 里必须重编）。

⚠️ **`kinds` 有一个已知会说谎的角落**（实测，2026-10-14）：`symbolic` 探出 `['m']`
（与真·开箱即用的 `cgi` 判得一模一样），但它的 `DESCRIPTION` 明写
`SystemRequirements: python, sympy (>= 1.5.1), mpmath (>= 1.0)` —— 本构建没有 Python
运行时 ⇒ **装上跑不动**。⇒ 这类包的**能力层需求 = `depends` 边**指向能力层条目
（`symbolic` → `pyodide`，配方见 `recipes/pyodide.md`）。
规模实测：144 个上游包里只有 **2 个**（`symbolic`、`pythonic`）。

> 该表示法**已落地并结案**（悬案 `questions/02` resolved；接缝 §2 判决：能力层 =
> `form:"tree"` 的普通条目 + 依赖边，**不引入新字段**）。本文曾把它错引成「接缝 §2 的
> `needs` 轴」——**已翻案，见 R-002**。能力层依赖是**硬依赖**（站点没供能力层 ⇒ `install`
> 响亮失败，2026-10-15 裁决，见 `mail/014`）。

★ **逐版真探**（2026-10-16，修 N5）：`kinds` 与 `size` **全部 52 条版本记录都从真字节探出**
（先逐条核 sha256 再 `detect_kinds`，fail-closed）—— 不再有"未经探包的作者主张"。
曾有的 1 条矛盾（`statistics-1.7.3` 声明 `['m','oct']` 而字节里 0 个 `.oct`，系上游索引手抄）
与 38 条空 `kinds`（`verified` 条目级、只覆盖选中版的根因）已全修。
`--probe` 已改**逐版探**（防再犯：探档案里全部版本，缺字节明说跳过、sha 不符拒探）。

★ **`versions[]` 版本候选集**（2026-10-16，用户点令「每版各带是否兼容」）：`--emit` 现在出
候选数组（条目内嵌不摊平），每条带 `stage`（`staged` 必带派生轴 / `withheld` 不许带 ——
**派生不出不许编**）；顶层标量与选中候选**同源**（防两处漂移）。
**全链已闭环**（五段：宿主 schema 三不变量 → 本仓 `--emit` → 宿主 `resolve()` → catalog →
浏览器；宿主三层对账全过）。**向后兼容有实测**：旧客户端只读顶层标量 ⇒ 8761 上
`accept-symbolic-seam` 9/0 不变。轴语义与三条不变量见 `port/README.md`。

## 用法

```bash
python3 tools/forge-shelf.py --list
python3 tools/forge-shelf.py --fetch quaternion --cache /path/to/cache
python3 tools/forge-shelf.py --probe quaternion --cache /path/to/cache
python3 tools/forge-shelf.py --verify --cache /path/to/cache
python3 tools/forge-shelf.py --emit out.json --octave 11.3.0
python3 tools/forge-shelf.py --add <包名>            # 从上游索引加新包档案
python3 tools/forge-shelf.py --selftest              # 45 条（三类用例齐备）
```

## 纪律

- **只上验证过的**：`verified: null` 的条目 `--emit` 默认跳过（`--allow-unverified` 才带）。
- **fail-closed**：sha256 不符 ⇒ 拒绝（`--fetch` / `--verify` 都查）。
- **零值守卫**：空货架 / 空缓存 / 空改动集 ⇒ 全部报错，不当"通过"。
- **每个子命令都有判据**，`--selftest` 三档齐备（正常不报 / 该报的必须报 / 空输入必须报）。
- **诚实优先于好看**：探到什么写什么 —— 上面那个 `['m']` 的谎就是这条纪律发现的。

## 边界（不做什么）

- **不托管站点 / 不装配字节 / 不运行服务**（纯客户端铁律；字节同源由宿主装配）。
- **不定义引擎接口**（引擎契约只能属于引擎 —— 见接缝 §8.1）。
- **不改宿主仓**（路径铁律）；宿主的消费面由宿主维护。

## 许可

本仓只含**元数据与配方**（上游公开事实 + sha256 + URL）。包本身的许可见各自 `COPYING`；
取包不改变上游许可。工具链 / 运行时的许可逐条记在 `recipes/*.md`。本仓自身 AGPL-3.0-or-later。
