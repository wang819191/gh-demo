# short-video-scripts

短视频脚本工作流示例项目。

服务电商短视频业务。脚本结构：钩子 → 正文 → 行动号召。

## 目录结构

- `scripts/generate_script.py` — 脚本生成器
- `templates/script_template.md` — 脚本模板
- `data/products.csv` — 商品数据

## 使用方法

```bash
python scripts/generate_script.py --product "无线耳机" --price 199
```

输出脚本骨架。人工润色后拍摄。

## 工作流

1. 填商品数据
2. 生成脚本骨架
3. 人工润色
4. 拍摄剪辑
5. 发布复盘

---

由 WorkBuddy 创建。