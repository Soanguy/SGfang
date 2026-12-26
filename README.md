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
python3 scripts/update_glyphs.py 品用行学掘千曾阅段它追溯通尽关近西算泛德
```

支持 `--dry-run` 预览；脚本只替换指定字符的字形与度量，其余内容不变，写入后会自动校验并更新修改时间。

## 许可

SIL Open Font License 1.1，详见 `LICENSE.txt`。
