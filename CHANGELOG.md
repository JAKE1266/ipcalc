# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。
## [1.0.2] - 2026-12-13

### 修复
- 内嵌的 cjktable 移入 `ipcalc._vendor`,安装时不再往环境里装顶层 `cjktable` 包。
  此前与真正的 cjktable(0.2.0)或其他同样内嵌它的系列工具一起安装时会互相覆盖:
  cjktable 被静默降级为 0.1.0、`wrap` 不可用
- 内嵌的 cjktable 副本随包附带 MIT 许可证

### 变更
- 新增源码布局回归测试,共 23 个单元测试

## [1.0.1] - 2026-11-30

### 修复
- CI 改为真实 wheel 构建与仓库外离线安装,覆盖 Ubuntu 24.04、Windows、macOS Intel
- 内嵌 cjktable,修复干净环境缺少运行时依赖的问题
- CLI 标准流统一 UTF-8,修复 cp1252 终端中文帮助/JSON 输出崩溃
- 新增 2 个编码回归测试,共 22 个单元测试

## [1.0.0] - 2026-11-28

### 新增
- 子网信息:归一化 CIDR / 网络地址 / 广播地址 / 子网掩码 / 反掩码 /
  地址总数 / 可用主机数 / 主机范围 / 私网判断(IPv4 与 IPv6)
- `/31` 与 `/32` 的可用主机数按业界惯例计算(2 与 1)
- 主机位非零的输入自动归一化(`strict=False`)
- `--split 前缀` 子网切分列举(超 4096 个结果保护性报错;`--limit` 控制)
- `--contains 地址` 包含判断(版本不匹配明确报错)
- `--json` 结构化输出
- 20 个单元测试(已知网络锚定);GitHub Actions 三系统 × 三 Python 版本 CI
