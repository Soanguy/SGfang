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

- 2026-12-27：修正字形 
    品用行学掘 千曾阅段它 追溯通尽关 近西算泛德 
    版匿名刻标 战系相随被 故曰天曹列 張衡云曜麗
    乎精衆列峙 各屬謂北云 機環皆隨兌 次王掖舍矛
    故鉤距廣客 妈猪棍嵌腌 焙伺石門蔚 夫議
    處龍電張振 旁禍晉馬白 豕目謂會亂
    孟榆當指色 周除赤灰執 藏夫匈軍霍
    路博將擊亏

## 许可

SIL Open Font License 1.1，详见 `LICENSE.txt`。
