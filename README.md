# 药娘的小药盒 💊🎀

收集熟悉的 HRT 药品包装，还原成可以转来转去的 3D 模型。

由 [Bat-airs](https://github.com/Bat-airs) 整理，提供 **GLB 模型、Blender 工程、扫描贴图和预览图**。模型根据包装扫描制作，具有独立六面材质和轻微边缘倒角。

## 小药盒收藏

| 药盒 | GLB 预览用模型 | Blender 工程 | 贴图情况 |
| --- | --- | --- | --- |
| 补佳乐 Progynova | [下载 GLB](models/progynova/补佳乐.glb) | [下载 .blend](models/progynova/补佳乐.blend) | 六面扫描，按素材方位标注对应 |
| 色普龙 Androcur | [下载 GLB](models/androcur/色普龙.glb) | [下载 .blend](models/androcur/色普龙.blend) | 正、背、上、下为扫描；左右端面为素色纸面 |
| 仙静 | [下载 GLB](models/xianjing/仙静.glb) | [下载 .blend](models/xianjing/仙静.blend) | 六面扫描；未标注的窄面方位按比例推定 |
| 泰补 Progynova 2 mg | [下载 GLB](models/thai-progynova/泰补.glb) | [下载 .blend](models/thai-progynova/泰补.blend) | 正、背、上、下为扫描；左右端面为素色纸面 |

### 补佳乐

![补佳乐模型正面预览](models/progynova/正面预览.png)

[背面预览](models/progynova/背面预览.png) · [模型说明](models/progynova/README.md)

### 色普龙

![色普龙模型正面预览](models/androcur/正面预览.png)

[背面预览](models/androcur/背面预览.png) · [模型说明](models/androcur/README.md)

### 仙静

![仙静模型正面预览](models/xianjing/正面预览.png)

[背面预览](models/xianjing/背面预览.png) · [模型说明](models/xianjing/README.md)

### 泰补

![泰补模型正面预览](models/thai-progynova/正面预览.png)

[背面预览](models/thai-progynova/背面预览.png) · [模型说明](models/thai-progynova/README.md)

## 只想转着看看？

1. 下载所需的 `.glb` 文件。在 GitHub 文件页点击 **Download raw file**，也可以下载整个仓库的 ZIP。
2. 打开 [glTF Viewer](https://gltf-viewer.donmccurdy.com/)，将下载的 GLB 拖进去。
3. 鼠标拖动旋转，滚轮缩放。

GLB 中已经内嵌贴图，不需要再单独下载纹理。`.blend` 工程也已打包贴图，可用 Blender 打开。

## 尺寸与还原范围

| 模型 | 估算尺寸：宽 × 高 × 厚 |
| --- | --- |
| 补佳乐 | 90 × 91.4 × 19.3 mm |
| 色普龙 | 120 × 46.9 × 39 mm |
| 仙静 | 90 × 71.5 × 20 mm |
| 泰补 | 100 × 75.4 × 33.3 mm |

尺寸根据扫描图比例估算，没有实测标尺。模型用于外观展示，未制作内部药板、纸张厚度结构或可展开盒盖。各盒面来源和方向假设见对应模型说明。

## 重建与验证

每个模型目录包含 `textures/`、`build_model.py` 和 `verify_model.py`。已使用 Blender 5.1.1 制作并验证 GLB 可独立重新导入。脚本需要 Blender 自带的 Python 环境。

例如，在仓库根目录运行：

```powershell
blender --background --python models/progynova/build_model.py
blender --background --python models/progynova/verify_model.py
```

重建会更新对应目录中的模型和预览图。其他模型替换目录名即可。

## 一起添置小药盒

欢迎 Fork 后提交 Pull Request，所有修改申请需经 **@Bat-airs** 审核同意才能合并。具体步骤见 [贡献指南](CONTRIBUTING.md)。

## 许可与署名

- 作者有权授权的原创模型、UV、场景和文档贡献，以其存在相应权利为限，采用 [CC BY 4.0](LICENSE)。署名请使用 **Bat-airs**，并链接到本仓库、保留许可信息及注明修改。
- 本仓库中的 Python 脚本采用 [MIT 许可](LICENSE-MIT)。
- **第三方包装设计、文字排版、商标、标志及其扫描贴图不在上述授权范围内**；此排除同样适用于嵌入 GLB、Blender 工程和预览图中的第三方元素。详见 [第三方权利说明](THIRD_PARTY_NOTICES.md)。

本项目与相关药品生产商或品牌不存在隶属或背书关系。模型用于包装外观记录与展示，包装图上的药品信息不是本项目提供的用药建议。
