# 最终版本与复核（第 1–3 组，16 首）

标准：《KRKE 第一组裁定记录》（含第 1 组 C 的裁定、第 2 组 A 的裁决、第 3 组 B 的裁定）。A、B、C 三人的原文件没有改动。

## 1. 产出

| 文件 | 内容 |
|---|---|
| `extraction/final/*.csv` | 合并后的最终表：images、realizations、renderings、lines、line_renderings，另有 poems、translations、translation_lines（取自 `data/`，共 20 首） |
| `extraction/merge_final.py` | 合并脚本：每组一个底本，按行对齐三人的意象，再套用裁定补丁 |
| `extraction/merge_patches.py` | 裁定补丁，一条决定一条记录 |
| `extraction/verify_final.py` | 把裁定记录的表格逐行与最终 CSV 对照 |
| `extraction/review_final.py` | 结构检查（`check_data.py` 之外的规则） |
| `extraction/final-verification.md` | 对照的逐行结果（560 行） |

重新生成：

```bash
python3 extraction/merge_final.py
python3 data/check_data.py extraction/final
python3 extraction/verify_final.py "<裁定记录>.docx" extraction/final-verification.md
python3 extraction/review_final.py
```

## 2. 合并规则

- **底本**：第 1 组用 B（id 与 label 符合 v0.3），第 2、3 组用 C（意象最全）。裁定取另一方的值时，从对齐的另一方复制。
- **删除与新增**：被裁为"不是意象"的整行（实现、渲染、images）一并删除；只有一方标出又被采纳的意象，从该方复制。
- **ID**：同一概念同一 id。`书`→`shu_letter`、`树`→`shu_tree`、`渚`→`zhu_islet`、`竹`→`zhu_bamboo`、`风`→`feng_wind`，君分为 `jun_cicada`、`jun_addressee`。
- **标注者字段**：全部 `annotation_method = HumanVerified`，`annotator = A+B+C`。
- **其他**：`has_emotional_turn` 的 `false` 一律清空（v0.3 第 8 节）；rendering_id 统一为 `<poem>_r_L<n>_<image_id>`；被改判的 outcome，rendering 的 note 改写为裁定理由。

最终规模：127 个中文意象实现，8 个 Added，110 个意象，135 个 rendering，28 个 line_renderings。第 1 组 40 个意象、2 个 Added，与记录一致。

## 3. 复核结果

- `check_data.py`：787 行，0 错误。
- `review_final.py`：无结构问题（见第 5 节的待办）。
- `verify_final.py`：对照记录的 560 个检查点，**536 个通过，12 个有差异，12 个无法自动解析**。有差异的 12 个中，8 个见下表，另外 4 个是复核后有意改动的（见第 3.1 节）。

### 8 个差异

| 位置 | 记录 | 最终 | 说明 |
|---|---|---|---|
| 江雪 L4 寒江雪 / 雪 BORDERLINE | 是 | 否 | B 的 BORDERLINE 针对合并成一个的 寒江雪；按裁定拆成 寒江 和 雪 后不再适用 |
| 月夜 L4 故乡、L5 弟 presence_en | Perceived | Remembered | 记录最终表在英文列没写 presence；A、B 对这两条英文 presence 一致，未被裁定，保留他们的值 |
| 相思 L1 红豆、南国，L2 枝，L3 君，L4 此物 presence_en | Perceived | Imagined | 同上 |

### 12 个无法自动解析，已逐条手查

全部与最终一致：

- **ID 或英文表面形式的裁定**（5 条）：`chan L4` 树 的英文写法；`夜雨` 的两处英文写法；`碧玉` 的英文写法；`织女` 的英文写法；`巴山` wikidata 已删除。
- **`line_renderings` 内容的裁定**（4 条）：`chan L6`、`chan L7`、`guohuaqinggong L2`、`qiuxi L4`，值取自 A。
- **`qiuxi` 秋光、夜色**（2 条）：英文一侧按记录处理（秋光无英文对应；夜色对应 the moon，不再另算 Added）。
- **`xiangsi` L1–L2 枝**：只是位置写法特殊，数值与记录一致。

### 3.1 对最终版本复核后的改动

| 位置 | 改动 | 与记录的关系 |
|---|---|---|
| 登高 L1 猿 英文 surface | 写回原句 `apes are whimpering` | 记录最终表写 `apes whimpering`，但 surface 必须是原句里连续的文字 |
| 江雪 L3 孤舟 outcome | 确认为 Generalized | 记录的决定表与理由摘要曾互相矛盾，现已定 |
| 江雪 L4 connection_mode | 改为 Juxtaposed，补一行 line_renderings（juxtaposition_broken=false） | 记录写 Connected。钓 的主语在 L3，不在本句，按守则第 8 节是并置 |
| 黄鹤楼 L1 黄鹤楼、故人 的汉语 tone | 留空 | 记录的"一方空采另一方"规则本来会填 Grieving。L3、L4 仍保留 Grieving；L1 英文一栏未动（故人 Lonely，黄鹤楼 Grieving） |
| 咏柳 L1 树 备注 | 清掉 `SYMBOL: parting` | 意象已定 NoSymbolism |
| 过华清宫 L3、江雪 L3 的 line_renderings 备注 | 改成与取值一致的理由 | 原备注与取值矛盾 |

## 4. 记录没规定，我自行处理的地方

- 相思 L3 的 君 用 `jun_addressee`，与 夜雨寄北 的 君 同概念同 id。
- 山居秋暝 L6 莲、竹里馆 L1 幽篁 的 `symbolism_lost`：记录只写"需补"，我填了 `false`（意象保留）。
- 过华清宫 L2 山顶 的 presence 保持 Perceived（记录只列了 门、红尘、妃子、骑、荔枝）。
- 新增意象的 `label_en`（鸣 call、风雨声 sound of wind and rain、翁 old man、千门 palace gates 等）是我拟的。
- 第 2 组"一方空采另一方"的机械规则使 黄鹤楼 L1、L3、L4 的汉语 tone 成为 Grieving，春芳 的 modality、tone 取 B 的值（黄鹤楼 L1 的汉语 tone 已按复核改为留空）。

## 5. 仍待办

- **Wikidata**：110 个意象中 47 个没有链接（后补了 16 个无歧义的普通名词）。A 没查到或没查的词保持空（登高 的猿、落木、客等，以及第 2 组全部，B、C 没填）。记录第 1 组的最后一项"核对 A 填写的其余 wikidata QID"也没做。
- **情感转折**：鸟鸣涧、竹里馆、江雪、咏柳、秋夕、早发白帝城 这 6 首没有标转折行，记录没有裁定。
- **symbolism 补判**：瀑布、尘土（仅英文新增意象）定为 NoSymbolism；客（登高 L5，漂泊者）定为 ConventionalSymbol，均为 A 的决定。
- **记录里留给会议的 7 个规则问题**：指代词、缺少"思念"语气值、比喻喻体算不算 Added、解释性复合词、象征属于酒还是杯、假设语境的 presence、深化与转折的界线。

## 6. 与上一条回答的矛盾

我前面说登高 L6 的 多病 不算意象，记录裁定为"标，BORDERLINE"（取 B）。最终版本按记录保留 多病。
