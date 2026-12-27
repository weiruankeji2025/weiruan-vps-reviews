# 威软 VPS 测评库 · weiruan-vps-reviews

结构化测评库：VPS / 真家宽 / 独立服务器的厂商、机型、价格、线路、库存口径、来源链接与核实日期，一条一档，可搜索筛选。

**口径（重要）**

- 只记录已核实事实；**不编造跑分、延迟、带宽实测**，未实测项逐条标注在 `unverified`。
- 库存时效性强：`stock_status` + `stock_note` + `verified_date` 一起看，下单前到厂商官网复核。
- 与现有项目互补、不重复：补货监控管实时库存（weiruan-restock / weiruan.org 补货分类），VPS 测速（speed/）与 IP 体检（ip/ / weiruan-ip-checker）管工具，VPS 面板（weiruan-vps-panel）管管理；本库只做结构化档案。

## 条目（2026-12-27）

| 厂商 | 机型 | 价格 | 库存口径 | 核实日期 |
|---|---|---|---|---|
| DMIT | LAX AS3 Pro TINY (pid=253) | $11.90/月 | 售罄蹲补货 | 2026-12-21 |
| DMIT | Pro Pocket (pid=254) | $17.90/月 | 未核实 | 2026-12-25 |
| HostDare | CSSD2 | $115.99/年 | 两次补货后售罄 | 2026-12-25 |
| TarekCloud | BF25-LA-RYZEN-START 3vCPU/2GB/40GB | ¥379.90/年 | 自用已购 | 2026-12-26 |
| 干杯云 | 真家宽 80Mbps/2TB 后限速 | ¥138/月 | 售罄 | 2026-12-27 |
| ResiUX | 真家宽 AT&T 德州/芝加哥 | ¥118/月 | 售罄 | 2026-12-27 |
| AaITR | 美国静态家宽 | $22.22/月起 | 售罄可预订 | 2026-12-27 |
| Psychz Networks | 洛杉矶 cMetal 独服 | $20/月清仓 | 未复核 | 2026-12-22 |

Psychz 为清仓价：续费涨价风险高、不限流量与续费同价未确认，只适合月付试，别年付或放重要数据（详见数据文件 `risks`）。

## 使用

- 网页：打开 `index.html`（静态页，深色终端风，手机单列；支持搜索/分类/库存筛选/排序）。开启 GitHub Pages 后即为在线版。
- 数据：`data/reviews.json`（`index.html` 内嵌同一份数据，校验脚本保证一致）。

## 校验与测试

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

新增条目必须带 `verified_date`、`source_label` 与非空 `unverified`；改数据后同步 `index.html` 内嵌 JSON，否则校验失败。

## 链接

- 网站：https://weiruan.org
- 项目集群：https://weiruan.org/index.php/projects/

MIT License.
