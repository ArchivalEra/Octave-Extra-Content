# shellcheck allowlist（Trust v2 迁移后现役 shell 扫描面）

> 工具：`shellcheck`。扫描面 = 本仓现役 shell 脚本（`.kimi-code/hooks/einfacht-next.sh`、`.kimi-code/hooks/selftest.sh`）。
> 原 `reflect-hooks/*.sh`、`gates-selftest.sh`、`.kimi-code/hooks/kimi-hook` 已于 2026-11-24 随 Einfacht Trust v2 迁移退役。
> 目标：**零 `-e` 豁免、真代码零 finding**。

## 复跑

```bash
shellcheck .kimi-code/hooks/einfacht-next.sh .kimi-code/hooks/selftest.sh
```
