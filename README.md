# 身体感受地图（body-sensation-map）

在三维人体上把不舒服的范围涂出来，页面会把它翻译成物理治疗师看得懂的描述，方便发给 AI 沟通。不需要懂解剖名词。

## 功能

- 七种感觉各用一种颜色（刺痛、酸胀、发紧、发麻、无力、卡 / 响、热 / 肿），按住身体涂抹，可以画点、片或一条线
- 男 / 女两种体型，切换时保留已涂的标记
- 自动生成文字：通俗的部位名称、解剖参考、范围大小、程度
- 在 claude.ai 里打开时，可以把四个视角的身体图和文字一起发给 Claude 并继续对话
- 标记只保存在当前浏览器的 localStorage 里

## 使用

直接用浏览器打开 `index.html`。需要联网，因为 three.js 和字体从 CDN 加载。

在 claude.ai 之外打开时，「发给 AI」不可用，请用「复制描述」把文字粘贴给任意 AI。

## 修改

| 文件 | 内容 |
| --- | --- |
| `src/body-map.html` | 页面源码：样式、三维场景、部位识别、对话 |
| `src/bodydata.json` | 人体网格数据（男女共用拓扑，顶点已压缩） |
| `build.py` | 把上面两个文件合成单文件 `index.html` |

改完 `src/` 后运行：

```bash
python3 build.py
```

## 人体模型来源

网格来自 [MakeHuman / MPFB2](https://github.com/makehumancommunity/mpfb2) 的 base mesh hm08 及其体型 target，这些资源以 CC0 1.0 发布。`bodydata.json` 由基础网格叠加 `asian-{male,female}-young` 和 `universal-{male,female}-young-maxmuscle-averageweight`（男 0.95、女 0.55）生成。

## 说明

部位名称是按涂抹位置推算的，交界处可能有偏差。页面和 AI 的回答仅供参考，不能代替面诊。外伤后剧痛、麻木或无力不断加重、发烧、大小便异常时，请尽快就医。
