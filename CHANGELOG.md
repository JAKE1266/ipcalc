# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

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
