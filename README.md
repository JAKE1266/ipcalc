> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit ipcalc** — 本仓库保留为历史参考。

# ipcalc

> 零依赖的子网计算器:网络地址 / 广播 / 掩码 / 可用主机 / 子网切分,
> IPv4 与 IPv6 双栈。基于标准库 `ipaddress`,CJK 对齐来自内嵌 cjktable。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-23%20passing-success)

## ✨ 特性

- 🧮 **完整子网信息**:归一化 CIDR / 网络地址 / 广播地址 / 子网掩码 / 反掩码 /
  地址总数 / 可用主机数 / 主机范围 / 私网判断
- 🪓 **子网切分**:`--split 前缀` 列举切分结果(超 4096 个保护性报错)
- 🎯 **包含判断**:`--contains 地址` 一眼确认地址是否落在网段内
- 🌐 **双栈**:IPv4 与 IPv6;主机位非零的输入自动归一化
- 📐 **/31 与 /32**:可用主机按业界惯例计算(2 与 1)
- 📤 **`--json`** 结构化输出;23 个单元测试(已知网络锚定);三系统真实 wheel CI

## 📦 安装

```bash
git clone https://github.com/JAKE1266/ipcalc.git
cd ipcalc
pip install .
ipcalc --help                    # 安装后直接使用

PYTHONPATH=src python -m ipcalc --help   # 或不安装,从源码运行
```

## 🚀 快速上手

```bash
ipcalc 192.168.1.0/24
ipcalc 10.0.0.0/8 --split 12          # 切成 16 个 /12
ipcalc 192.168.1.0/24 --contains 192.168.1.55
ipcalc 2001:db8::/32 --json           # IPv6 同样支持
```

### 效果预览

```
网络        192.168.1.0/24
网络地址    192.168.1.0
广播地址    192.168.1.255
子网掩码    255.255.255.0
反掩码      0.0.0.255
地址族      IPv4
地址总数    256
可用主机    254
主机范围    192.168.1.1 → 192.168.1.254
私网        是
```

## ❓ 常见问题

**Q: 输入 192.168.1.5/24 会怎样?**
自动归一化为 192.168.1.0/24(不因主机位非零而报错)。

**Q: /31 和 /32 的可用主机怎么算?**
按业界惯例:/31 有 2 个可用地址(点对点链路),/32 有 1 个;
其余网络扣除网络地址与广播地址。

**Q: 切分结果太多怎么办?**
超过 4096 个子网会保护性报错;`--limit` 控制列举数量(默认 32)。

**Q: 想发布到 PyPI?**
`ipcalc` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
ipcalc/
├── .github/workflows/ci.yml   # CI:真实 wheel × 三系统 × Python 3.9-3.13
├── src/
│   └── ipcalc/
│       ├── _vendor/cjktable/      # 私有内嵌的 CJK 排版微库(不安装为顶层包)
│       ├── core/network.py        # 子网信息 / 切分 / 包含判断(标准库 ipaddress)
│       └── cli.py                 # 命令行入口(对齐排版来自私有内嵌的 cjktable)
├── tests/                     # 23 个单元测试 + 已安装冒烟
├── MANIFEST.in
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--table` 输出给定掩码下的全部子网规格
- [ ] 反向查询:给出起止地址推算最小覆盖 CIDR
- [ ] IPv6 地址缩写规范化选项

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
