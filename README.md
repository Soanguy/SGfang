# SGfang

SGfang 字体项目，基于桃之夭夭仿宋体（原 `taozhiyaoyaofangsongti`）改名并做字形修正。字体名为 **SGfang**，PostScript 名为 **SGfang-Regular**。

## 文件

| 路径 | 说明 |
| --- | --- |
| `SGfang.ttf` | 发布用字体 |
| `assets/SGfang-Regular.ttf` | 修正后从 Glyphs 导出的字体，用于同步字形 |
| `assets/taozhiyaoyaofangsongti.ttf` | 原始字体备份 |
| `scripts/update_glyphs.py` | 将修正字形同步到 `SGfang.ttf` 的脚本 |

## 更新字形

修改并导出 `assets/SGfang-Regular.ttf` 后，运行：

```bash
# 依赖：pip install fonttools
python3 scripts/update_glyphs.py 品用行学
```

支持 `--dry-run` 预览；脚本只替换指定字符的字形与度量，其余内容不变，写入后会自动校验并更新修改时间。

## 更新记录

已修正字形：

品用行学掘千曾阅段它追溯通尽关近西算泛德版匿名刻标
战系相随被故曰天曹列張衡云曜麗乎精衆峙各屬謂北機環
皆隨兌次王掖舍矛鉤距廣客妈猪棍嵌腌焙伺石門蔚夫議處
龍電振旁禍晉馬白豕目會亂孟榆當指色路博將擊亏周除赤
灰執藏匈軍霍工寸己专比区化仇币仍凶引幻未且叹匆犯兰
处汉宁礼母扫压吊先迁传休伏任华仰伪企爷冰污农讽设访
导阳阶妇好孝更连足吹员秀佣你役坐龟岛床间判沉怀宏证
诊尾陆鸡纳纲忍纺拢拣译鯖鰯界档息呈岗帐奉拐拖拥披茅
柜析板枣雨奔轰咐败知图肿狗净育佳让迫往鸣炊律盆勉狭
狮独狱狠急饶弯度姿阀疮类首炮浓宫宪祖神语祝眉院娃泻
性泥宗话承姓毒城挪宜线练驻帮荡砖耍残鸦昨骂哗咳罚响
适俭鬼香会阵苍芦卷巷

## 许可

SIL Open Font License 1.1，详见 `LICENSE.txt`。
