"""Adjudication decisions (groups 1-3) as patches on the base annotator's rows. See merge_final.py.

Entry patches are (poem, line, key, ops). `key` is a label or a surface form of the base entry ("en:xxx" for an
Added image). Ops: "zh.col" / "en.col" / "rend.col" / "img.col" = value or "@A" (copy the aligned annotator's value);
"zh"/"en"/"rend"/"img" = "@A" (replace the whole row); pres_zh / pres_en; bl_zh = (flag, reason); id; drop.
Source of each decision: group 1 = C's adjudication record, group 2 = A's adjudication, group 3 = B's adjudication
(all as written in "KRKE 第一组裁定记录").
"""
BL = lambda flag, reason="": (flag, reason)

# ---------------------------------------------------------------------------------------------
# Group 1 (base B; A is the other annotator; adjudicator C)
# ---------------------------------------------------------------------------------------------
G1 = [
    # 登高
    ("denggao", 1, "风", {"zh.surface_form": "风急", "en.surface_form": "sharp gale"}),
    ("denggao", 1, "天", {"zh.surface_form": "天高", "en.surface_form": "wide sky", "en.contextual_tone": "Lofty"}),
    ("denggao", 1, "猿", {"en.surface_form": "apes are whimpering"}),
    ("denggao", 5, "客", {"img.symbolism": "ConventionalSymbol"}),
    ("denggao", 3, "en:waterfall", {"img.symbolism": "NoSymbolism"}),
    ("denggao", 8, "en:dust", {"img.symbolism": "NoSymbolism"}),
    ("denggao", 2, "渚", {"en.surface_form": "clear lake"}),
    ("denggao", 2, "沙", {"en.surface_form": "white sand"}),
    ("denggao", 2, "鸟", {"zh.contextual_tone": "", "en.contextual_tone": ""}),
    ("denggao", 4, "长江", {"en.surface_form": "long river"}),
    ("denggao", 7, "鬓", {"en.surface_form": "bitter frost on my temples"}),
    # 春望
    ("chunwang", 1, "国", {"zh.contextual_tone": "Desolate", "en.contextual_tone": "Desolate", "en.surface_form": "country"}),
    ("chunwang", 5, "烽火", {"rend.outcome": "Retained", "rend.symbolism_lost": "false", "rend.symbolism_explained": "false"}),
    ("chunwang", 6, "家书", {"bl_zh": BL(False), "img.symbolism": "ConventionalSymbol", "img.conventional_connotation": "Nostalgic",
                           "rend.symbolism_lost": "false", "rend.symbolism_explained": "false", "en.surface_form": "message from home"}),
    ("chunwang", 7, "白头", {"img.conventional_connotation": "Grieving"}),
    ("chunwang", 8, "簪", {"en.surface_form": "hairpins"}),
    # 月夜忆舍弟
    ("yueyeyishedi", 1, "鼓", {"img.label_zh": "戍鼓", "img.label_en": "garrison drum", "en.surface_form": "drums portending battle"}),
    ("yueyeyishedi", 1, "人", {"en.surface_form": "wanderer", "en.contextual_tone": "Anxious"}),
    ("yueyeyishedi", 3, "露", {"en.contextual_tone": "", "en.surface_form": "dews"}),
    ("yueyeyishedi", 3, "en:frost", {"drop": True}),
    ("yueyeyishedi", 4, "月", {"en.surface_form": "moonlight"}),
    ("yueyeyishedi", 4, "故乡", {"en.surface_form": "home"}),
    ("yueyeyishedi", 5, "弟", {"rend.outcome": "Generalized"}),
    ("yueyeyishedi", 7, "书", {"pres_en": "Imagined"}),
    ("yueyeyishedi", 8, "兵", {"drop": True}),
    # 相思
    ("xiangsi", 1, "南国", {"rend.outcome": "Explicated", "en.surface_form": "your southland",
                          "rend.note+": "your is counted here as an added word and again as the English counterpart of 君 (L3)"}),
    ("xiangsi", 3, "君", {"id": "jun_addressee", "rend.note+": "the same English word your also counts as an added word on 南国 (L1)"}),
]

# ---------------------------------------------------------------------------------------------
# Group 2 (base C; B is the other annotator; adjudicator A)
# ---------------------------------------------------------------------------------------------
G2 = [
    # 山居秋暝
    ("shanjuqiuming", 1, "新雨", {"zh.sensory_modality": "@B", "zh.contextual_tone": "@B", "en.sensory_modality": "@B"}),
    ("shanjuqiuming", 3, "松", {"rend.symbolism_lost": "false"}),
    ("shanjuqiuming", 4, "石", {"rend.outcome": "Retained", "zh.contextual_tone": "Serene", "en.contextual_tone": "Serene",
                              "rend.note+": "crystal renders 清 of 清泉, moved onto the stones: not an added word"}),
    ("shanjuqiuming", 5, "竹喧", {"rend.symbolism_lost": "false"}),
    ("shanjuqiuming", 5, "浣女", {"en.contextual_tone": "Serene"}),
    ("shanjuqiuming", 6, "莲", {"rend.outcome": "Substituted", "rend.symbolism_lost": "false",
                              "zh.note+": "SYMBOL: purity (莲)"}),
    ("shanjuqiuming", 7, "春芳", {"zh.sensory_modality": "Visual", "zh.contextual_tone": "Serene",
                                "rend.note+": "springtime is a time word, not an image: no English counterpart"}),
    ("shanjuqiuming", 8, "en:Prince", {"drop": True}),
    # 鸟鸣涧
    ("niaomingjian", 3, "月", {"rend.symbolism_lost": "false"}),
    ("niaomingjian", 4, "鸣", {"img.label_zh": "鸣", "img.label_en": "call", "id": "ming"}),
    # 竹里馆
    ("zhulikuan", 1, "独坐", {"drop": True}),
    ("zhulikuan", 1, "幽篁", {"rend.symbolism_lost": "false", "zh.note+": "SYMBOL: integrity (竹)"}),
    ("zhulikuan", 2, "琴", {"zh.surface_form": "琴", "en.surface_form": "my lute", "rend.symbolism_lost": "true"}),
    ("zhulikuan", 4, "明月", {"rend.symbolism_lost": "false"}),
    # 春晓
    ("chunxiao", 3, "风", {"drop": True}),
    ("chunxiao", 3, "声", {"drop": True}),
    ("chunxiao", 3, "雨", {"zh.surface_form": "风雨声", "img.label_zh": "风雨声", "img.label_en": "sound of wind and rain"}),
    ("chunxiao", 4, "花", {"zh.contextual_tone": "Grieving"}),
    # 江雪
    ("jiangxue", 1, "鸟", {"zh.sensory_modality": "Visual", "en.sensory_modality": "Visual"}),
    ("jiangxue", 2, "人踪", {"zh.sensory_modality": "Visual", "en.sensory_modality": "Visual"}),
    ("jiangxue", 3, "孤舟", {"rend.outcome": "Generalized"}),
    ("jiangxue", 3, "渔翁", {"img.label_zh": "翁", "img.label_en": "old man", "img.symbolism": "ConventionalSymbol",
                           "rend.symbolism_lost": "true", "rend.symbolism_explained": "false",
                           "zh.note+": "SYMBOL: the recluse fisherman"}),
    # 黄鹤楼送孟浩然
    ("huanghelousong", 1, "故人", {"zh.contextual_tone": "", "en.contextual_tone": "Lonely"}),
    ("huanghelousong", 1, "黄鹤楼", {"zh.contextual_tone": "", "img.allusion_source": "@B", "bl_zh": BL(True, "place name tied to a legend")}),
    ("huanghelousong", 2, "扬州", {"zh.contextual_tone": "Joyful", "pres_zh": "Imagined", "pres_en": "Imagined"}),
    ("huanghelousong", 3, "帆", {"bl_zh": BL(True, "the sail and its shadow as one image")}),
    ("huanghelousong", 3, "空", {"img.label_zh": "天", "img.label_en": "sky"}),
    ("huanghelousong", 4, "长江", {"img.symbolism": "ConventionalSymbol", "rend.symbolism_lost": "false",
                                 "rend.symbolism_explained": "false"}),
    ("huanghelousong", 4, "天际", {"en.contextual_tone": "Lonely"}),
]

# ---------------------------------------------------------------------------------------------
# Group 3 (base C; A is the other annotator; adjudicator B)
# ---------------------------------------------------------------------------------------------
G3 = [
    # 蝉
    ("chan", 1, "难饱", {"drop": True}),
    ("chan", 4, "树", {"zh.contextual_tone": "Desolate", "en.contextual_tone": "Desolate"}),
    ("chan", 5, "梗", {"rend.outcome": "Retained", "rend.symbolism_lost": "false", "rend.symbolism_explained": "false",
                      "img.symbolism": "ConventionalSymbol", "zh.note+": "SYMBOL: an unsettled, drifting life (萍梗)"}),
    ("chan", 6, "故园", {"rend.outcome": "Retained", "pres_zh": "Remembered", "pres_en": "Remembered", "bl_zh": BL(True, "a place only thought of")}),
    ("chan", 7, "君", {"img.label_zh": "君", "img.label_en": "you (the cicada)", "id": "jun_cicada"}),
    ("chan", 8, "我", {"drop": True}),
    ("chan", 8, "举家", {"drop": True}),
    # 夜雨寄北
    ("yeyujibei", 1, "君", {"img.label_zh": "君", "img.label_en": "you (the addressee)", "id": "jun_addressee"}),
    ("yeyujibei", 2, "雨", {"img.label_zh": "夜雨", "img.label_en": "night rain", "zh.sensory_modality": "Auditory"}),
    ("yeyujibei", 3, "烛", {"zh.contextual_tone": "Nostalgic", "en.contextual_tone": "Nostalgic"}),
    ("yeyujibei", 4, "雨", {"img.label_zh": "夜雨", "img.label_en": "night rain", "en.sensory_modality": "Auditory"}),
    # 咏柳
    ("yongliu", 1, "柳", {"zh.note": "", "img.label_zh": "树", "img.label_en": "tree", "img.symbolism": "NoSymbolism",
                         "rend.symbolism_lost": "", "rend.symbolism_explained": ""}),
    ("yongliu", 1, "碧玉", {"img.referent_category": "Artifact", "img.symbolism": "NoSymbolism"}),
    ("yongliu", 2, "+", ("A", "万条", {})),
    ("yongliu", 4, "风", {"img.label_zh": "春风", "img.label_en": "spring wind", "img.symbolism": "ConventionalSymbol",
                         "img.conventional_connotation": "Joyful", "rend.symbolism_lost": "false", "rend.symbolism_explained": "false"}),
    ("yongliu", 4, "剪刀", {"zh.contextual_tone": "", "en.contextual_tone": ""}),
    ("yongliu", 3, "en:tailor", {"pres_en": "Imagined", "en.sensory_modality": ""}),
    # 过华清宫
    ("guohuaqinggong", 1, "锦绣", {"zh.surface_form": "绣", "img.label_zh": "绣", "img.label_en": "embroidery"}),
    ("guohuaqinggong", 2, "山", {"img.label_zh": "山顶", "img.label_en": "hilltop"}),
    ("guohuaqinggong", 2, "门", {"img.label_zh": "千门", "img.label_en": "palace gates", "id": "qianmen", "rend.outcome": "Retained",
                               "pres_zh": "Imagined", "pres_en": "Imagined"}),
    ("guohuaqinggong", 3, "骑者", {"img.label_zh": "骑", "img.label_en": "rider", "pres_zh": "Imagined", "pres_en": "Imagined"}),
    ("guohuaqinggong", 3, "尘", {"pres_zh": "Imagined", "pres_en": "Imagined"}),
    ("guohuaqinggong", 3, "妃子", {"rend.outcome": "Substituted", "zh.contextual_tone": "", "en.contextual_tone": "",
                                 "pres_zh": "Imagined", "pres_en": "Imagined"}),
    ("guohuaqinggong", 4, "荔枝", {"bl_zh": BL(False), "img.symbolism": "NoSymbolism", "img.allusion_source": "@A",
                                 "rend.symbolism_lost": "", "rend.symbolism_explained": "", "pres_zh": "Imagined", "pres_en": "Imagined"}),
    ("guohuaqinggong", 4, "en:steeds", {"pres_en": "Imagined"}),
    # 秋夕
    ("qiuxi", 1, "秋光", {"bl_zh": BL(False)}),
    ("qiuxi", 1, "画屏", {"rend.outcome": "Retained", "rend.note+": "modifier lost: 画"}),
    ("qiuxi", 2, "扇", {"rend.outcome": "Explicated", "zh.note+": "SYMBOL: the neglected woman (秋扇见捐)"}),
    ("qiuxi", 2, "萤", {"img.symbolism": "ConventionalSymbol", "img.conventional_connotation": "Desolate",
                       "rend.symbolism_lost": "true", "rend.symbolism_explained": "false", "en.contextual_tone": ""}),
    ("qiuxi", 3, "夜色", {"zh.contextual_tone": "Desolate", "en": "@A", "rend": "@A"}),
    ("qiuxi", 3, "阶", {"rend.outcome": "Explicated", "zh.contextual_tone": "Desolate", "en.contextual_tone": "Desolate"}),
    ("qiuxi", 3, "水", {"zh.contextual_tone": "Desolate"}),
    ("qiuxi", 3, "en:moon", {"drop": True}),
    ("qiuxi", 4, "牵牛织女星", {"drop": True}),
    ("qiuxi", 4, "+", ("A", "牵牛", {})),
    ("qiuxi", 4, "+", ("A", "织女", {})),
    ("qiuxi", 4, "en:River", {"img.label_zh": "天河", "img.label_en": "River of Heaven", "id": "tianhe", "img.symbolism": "ConventionalSymbol",
                              "en.note+": "SYMBOL: separated lovers"}),
    # 早发白帝城
    ("zaofabaidicheng", 1, "云", {"img.symbolism": "NoSymbolism", "img.conventional_connotation": ""}),
    ("zaofabaidicheng", 2, "江陵", {"pres_zh": "Imagined", "pres_en": "Imagined"}),
    ("zaofabaidicheng", 3, "两岸", {"drop": True}),
    ("zaofabaidicheng", 3, "猿声", {"bl_zh": BL(False), "rend.outcome": "Substituted", "rend.symbolism_lost": "false",
                                  "rend.symbolism_explained": "false", "img.symbolism": "ConventionalSymbol",
                                  "img.conventional_connotation": "Grieving"}),
    ("zaofabaidicheng", 4, "舟", {"rend.outcome": "Specified"}),
]
ENTRY_PATCHES = {1: G1, 2: G2, 3: G3}

# ---------------------------------------------------------------------------------------------
# Lines and line renderings
# ---------------------------------------------------------------------------------------------
def LP(poem, line, line_ops=None, lr=None):
    ops = {}
    if line_ops is not None:
        ops["line"] = line_ops
    if lr is not None:
        ops["lr"] = lr
    return {"poem": poem, "line": line, "ops": ops}


LINE_PATCHES = {
    1: [
        LP("chunwang", 3, lr={"turn_lost": "false"}),
        LP("yueyeyishedi", 6, {"has_emotional_turn": "", "turn_description": ""}, lr="drop"),
    ],
    2: [
        LP("shanjuqiuming", 5, {"connection_mode": "Juxtaposed"}, lr="@B"),
        LP("shanjuqiuming", 6, {"connection_mode": "Juxtaposed"}, lr="@B"),
        LP("zhulikuan", 1, {"connection_mode": ""}),
        LP("zhulikuan", 2, {"connection_mode": "Juxtaposed"},
           lr={"juxtaposition_broken": "false", "added_connective": "", "turn_lost": "",
               "note": "only 'and' joins the lute and the whistling, which states no relation"}),
        LP("zhulikuan", 3, lr={"juxtaposition_broken": "false"}),
        LP("chunxiao", 3, {"connection_mode": ""}),
        LP("jiangxue", 3, lr={"juxtaposition_broken": "false", "note": "the English keeps the little boat and the bamboo cloak side by side; the old man appears in L4"}),
        LP("jiangxue", 4, {"connection_mode": "Juxtaposed"}, lr={"juxtaposition_broken": "false", "added_connective": "", "turn_lost": "", "note": "钓 links the old man (L3, not in this line) to the snow, not 寒江 to 雪; the English joins them in the compound river-snow without a relating word"}),
        LP("huanghelousong", 2, {"connection_mode": "Juxtaposed"}, lr="@B"),
        LP("huanghelousong", 3, {"connection_mode": "Juxtaposed", "has_emotional_turn": "@B", "turn_description": "@B"},
           lr={"juxtaposition_broken": "true", "added_connective": "becomes one with", "turn_lost": "false"}),
    ],
    3: [
        LP("chan", 5, {"connection_mode": "", "has_emotional_turn": "", "turn_description": ""}, lr="drop"),
        LP("chan", 6, {"connection_mode": "Juxtaposed"}, lr="@A"),
        LP("chan", 7, {"has_emotional_turn": "true", "turn_description": "@A| L5 shifts the focus from the cicada to the speaker but is not a turn: the same sense of being unrewarded continues."}, lr="@A"),
        LP("chan", 8, {"connection_mode": ""}),
        LP("yongliu", 2, {"connection_mode": "Connected"}),
        LP("guohuaqinggong", 2, {"connection_mode": "Juxtaposed"}, lr="@A"),
        LP("guohuaqinggong", 3, lr={"added_connective": "raised; won", "note": "the verb raised relates the steed to the dust and won relates it to the smiles; which is only a relative pronoun"}),
        LP("qiuxi", 4, {"connection_mode": "Juxtaposed"}, lr="@A"),
        LP("zaofabaidicheng", 3, {"connection_mode": ""}),
    ],
}

REND_NOTES = {
    ("chunwang", 5, "烽火"): "Retained (adjudicated): war-fires keeps the symbolic meaning of the signal fire.",
    ("yueyeyishedi", 5, "弟"): "Generalized (adjudicated): 弟 is specifically a younger brother; brothers loses the age relation; added: my.",
    ("xiangsi", 1, "南国"): "Explicated (adjudicated): your has no counterpart in the source line. your is counted here as an added word and again as the English counterpart of 君 (L3).",
    ("shanjuqiuming", 4, "石"): "Retained (adjudicated): crystal renders 清 of 清泉, moved onto the stones; not an added word.",
    ("shanjuqiuming", 6, "莲"): "Substituted (adjudicated): lotus-leaves is a part of the plant, not a kind of lotus (cf. 花 -> petals in 春望).",
    ("shanjuqiuming", 7, "春芳"): "Omitted (adjudicated): springtime is a time word, not an image, so the spring blossoms have no counterpart.",
    ("chunxiao", 1, "眠"): "Substituted (adjudicated): awake takes the place of sleeping at the same position; Omitted is the other reading.",
    ("jiangxue", 2, "人踪"): "Specified (adjudicated): a footprint is one kind of human trace.",
    ("jiangxue", 3, "孤舟"): "Generalized (adjudicated, confirmed in the review of the final version): little replaces 孤 and the head word is boat.",
    ("chan", 5, "梗"): "Retained (adjudicated): 梗犹泛 is a piece of wood drifting on the water; driftwood is the same thing. The drifting-life symbol is kept, not explained.",
    ("chan", 6, "故园"): "Retained (adjudicated): 故园 is the garden of the old home and garden is the same concept (read as hometown, the garden would be a part: Substituted); my renders 故.",
    ("guohuaqinggong", 2, "门"): "Retained (adjudicated): label 千门 means the palace gates; palace doors is the same concept, palace renders 千门.",
    ("guohuaqinggong", 3, "妃子"): "Substituted (adjudicated): mistress is not a broader kind of 妃子, a ranked consort; fair is added.",
    ("qiuxi", 1, "画屏"): "Retained (adjudicated); modifier lost: 画.",
    ("qiuxi", 2, "扇"): "Explicated (adjudicated): possessive her added. The autumn-fan symbol is lost for the English reader.",
    ("qiuxi", 3, "阶"): "Explicated (adjudicated): head word staircase is the same concept; her added; modifier lost: 天.",
    ("zaofabaidicheng", 3, "猿声"): "Substituted (adjudicated): ape and monkey are sister concepts; the cries still sound plaintive but the journey is joyful, so the symbol is not lost.",
    ("zaofabaidicheng", 4, "舟"): "Specified (adjudicated): skiff is narrower than boat; the English uses a verb (skiffed).",
}

WIKIDATA = {
    "千门": "https://www.wikidata.org/entity/Q53060",
    "烛": "https://www.wikidata.org/entity/Q12888135",
    "扇": "https://www.wikidata.org/entity/Q193220",
    "萤": "https://www.wikidata.org/entity/Q25420",
    "云": "https://www.wikidata.org/entity/Q8074",
    "舟": "https://www.wikidata.org/entity/Q35872",
    "木": "https://www.wikidata.org/entity/Q10884",
    "碧玉": "https://www.wikidata.org/entity/Q175089",
    "天河": "https://www.wikidata.org/entity/Q321",
    "瀑布": "https://www.wikidata.org/entity/Q34038",
    "病": "https://www.wikidata.org/entity/Q814207",
    "杯": "https://www.wikidata.org/entity/Q81727",
    "雨": "https://www.wikidata.org/entity/Q7925",
    "雪": "https://www.wikidata.org/entity/Q7561",
    "江": "https://www.wikidata.org/entity/Q4022",
    "马": "https://www.wikidata.org/entity/Q726",
    "叶": "https://www.wikidata.org/entity/Q33971",
    "阶": "https://www.wikidata.org/entity/Q12511",
    "绣": "https://www.wikidata.org/entity/Q18281",
    "妃子": "https://www.wikidata.org/entity/Q2719946",
    "裁缝": "https://www.wikidata.org/entity/Q242468",
    "天气": "https://www.wikidata.org/entity/Q11663",
    "声": "https://www.wikidata.org/entity/Q11461",
    "台": "https://www.wikidata.org/entity/Q641406",
    "林": "https://www.wikidata.org/entity/Q4421",
}
