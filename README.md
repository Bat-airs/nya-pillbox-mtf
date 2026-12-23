# 药娘的小药盒 / Nya Pillbox 💊🎀

收集熟悉的 HRT 药品包装，还原成可以转来转去的 3D 模型。

A cute collection of familiar HRT medicine packages, recreated as 3D models you can spin around.

由 [Bat-airs](https://github.com/Bat-airs) 整理，提供 **GLB 模型、Blender 工程、扫描贴图和预览图**。各模型具有独立六面材质和轻微边缘倒角。

Curated by [Bat-airs](https://github.com/Bat-airs), with **GLB models, Blender projects, scanned textures and renders**. Each carton has six face materials and subtly beveled edges.

## 小药盒收藏 / The collection

| 药盒 / Package | 预览模型 / Model | 工程 / Project | 贴图情况 / Texture coverage |
| --- | --- | --- | --- |
| 补佳乐 / Progynova | [GLB](models/progynova/progynova.glb) | [Blender](models/progynova/progynova.blend) | 六面扫描 / Six scanned faces |
| 色普龙 / Androcur | [GLB](models/androcur/androcur.glb) | [Blender](models/androcur/androcur.blend) | 四面原图；左右素色 / Four reference faces; plain end panels |
| 仙静 / Xianjing | [GLB](models/xianjing/xianjing.glb) | [Blender](models/xianjing/xianjing.blend) | 六面扫描；窄面方位推定 / Six scans; narrow-panel orientation inferred |
| 泰国补佳乐 / Thai Progynova | [GLB](models/thai-progynova/thai-progynova.glb) | [Blender](models/thai-progynova/thai-progynova.blend) | 四面原图；左右素色 / Four reference faces; plain end panels |

### 补佳乐 / Progynova

![Progynova front preview / 正面预览](models/progynova/preview-front.png)

[背面预览 / Back preview](models/progynova/preview-back.png) · [模型说明 / Model notes](models/progynova/README.md)

### 色普龙 / Androcur

![Androcur front preview / 正面预览](models/androcur/preview-front.png)

[背面预览 / Back preview](models/androcur/preview-back.png) · [模型说明 / Model notes](models/androcur/README.md)

### 仙静 / Xianjing

![Xianjing front preview / 正面预览](models/xianjing/preview-front.png)

[背面预览 / Back preview](models/xianjing/preview-back.png) · [模型说明 / Model notes](models/xianjing/README.md)

### 泰国补佳乐 / Thai Progynova

![Thai Progynova front preview / 正面预览](models/thai-progynova/preview-front.png)

[背面预览 / Back preview](models/thai-progynova/preview-back.png) · [模型说明 / Model notes](models/thai-progynova/README.md)

## 只想转着看看？ / Just want to look around?

1. 下载所需的 `.glb`；在 GitHub 文件页点击 **Download raw file**，或下载整个仓库 ZIP。 / Download a `.glb` using **Download raw file** on its GitHub page, or download the repository ZIP.
2. 打开 [glTF Viewer](https://gltf-viewer.donmccurdy.com/)，拖入 GLB。 / Open [glTF Viewer](https://gltf-viewer.donmccurdy.com/) and drop in the GLB.
3. 拖动旋转，滚轮缩放。 / Drag to rotate and scroll to zoom.

GLB 中已内嵌贴图，无需额外下载纹理；Blender 工程也已打包贴图。

GLB textures are embedded, so no separate textures are needed. Blender projects also include packed textures.

## 尺寸与还原范围 / Dimensions and scope

| 模型 / Model | 估算宽 × 高 × 厚 / Estimated width × height × depth |
| --- | --- |
| 补佳乐 / Progynova | 90 × 91.4 × 19.3 mm |
| 色普龙 / Androcur | 120 × 46.9 × 39 mm |
| 仙静 / Xianjing | 90 × 71.5 × 20 mm |
| 泰国补佳乐 / Thai Progynova | 100 × 75.4 × 33.3 mm |

尺寸根据扫描比例估算，没有实测标尺。模型仅包含外观，不含内部药板、纸张厚度结构或可展开盒盖。盒面来源及推定方向见各模型说明。

Dimensions are estimated from scan proportions without physical measurements. Models cover the exterior only, without internal blister packs, paperboard thickness or opening flaps. Source coverage and inferred orientations are documented with each model.

## 重建与验证 / Rebuilding and verification

各模型目录包含 `textures/`、`build_model.py` 和 `verify_model.py`。模型使用 Blender 5.1.1 制作，并验证 GLB 可以独立重新导入；脚本需要 Blender 自带的 Python 环境。

Each model directory includes `textures/`, `build_model.py` and `verify_model.py`. Models were created with Blender 5.1.1 and their GLBs were tested by standalone reimport. Scripts run in Blender's Python environment.

在仓库根目录运行，例如： / From the repository root, for example:

```powershell
blender --background --python models/progynova/build_model.py
blender --background --python models/progynova/verify_model.py
```

重建会更新对应目录中的模型及预览；其他模型替换目录名即可。所有仓库文件名使用英文。

Rebuilding updates the model and renders in that directory. Substitute another model directory as needed. All repository filenames use English.

## 一起添置小药盒 / Contributing

**加入我们，用你手头已有的东西，为这份小药盒收藏添上一份贡献吧！** 💊🎀 手边的药盒、说明书、清晰照片或扫描件，都可以成为新的素材。你可以分享包装各面的图片、补充尺寸和版本信息，也可以参与建模、修正贴图或完善翻译。每一份小小的贡献，都能让收藏更完整。

**Join us and contribute with what you already have!** 💊🎀 A medicine carton, leaflet, clear photo or scan can become a new reference. Share pictures of the package faces, add measurements and edition details, make models, correct textures or improve translations. Every little contribution helps our collection grow.

素材和建议可通过 [Issue](https://github.com/Bat-airs/nya-pillbox-mtf/issues) 分享；模型和文件修改可提交 Pull Request。

Share references and suggestions through an [issue](https://github.com/Bat-airs/nya-pillbox-mtf/issues), or submit models and file changes through a pull request.

欢迎 Fork 并提交 Pull Request，修改申请须经 **@Bat-airs** 审核同意。步骤见 [贡献指南 / Contributing guide](CONTRIBUTING.md)。

Forks and pull requests are welcome. Changes submitted by contributors require approval from **@Bat-airs**. See the [contributing guide](CONTRIBUTING.md).

## 许可与使用 / Licensing and reuse

- **CC0 1.0**：Bat-airs 将其有权授权的原创模型、UV、场景和文档贡献，以其存在相应权利为限，采用 [CC0 1.0](LICENSE) 公共领域贡献方式提供。允许复制、修改、再分发和商用，无需请求许可或署名；欢迎自愿署名。 / **CC0 1.0**: Bat-airs dedicates original model, UV, scene and documentation contributions to the public domain under [CC0 1.0](LICENSE), to the extent applicable rights are held. Copying, modification, redistribution and commercial use do not require permission or attribution. Credit is welcome but optional.
- Python 脚本采用 [MIT 许可 / MIT License](LICENSE-MIT)。 / Python scripts use the [MIT License](LICENSE-MIT).
- **第三方包装设计、文字排版、商标、标志及扫描贴图不在上述授权范围内**，包括嵌入模型、工程和预览图中的相关元素。 / **Third-party packaging artwork, typography, trademarks, logos and scans are excluded**, including these elements embedded in models, projects and renders. See [第三方权利说明 / Third-party notices](THIRD_PARTY_NOTICES.md).

本项目与相关品牌或制造商不存在隶属或背书关系。包装图用于外观记录，不构成用药建议。

This project is not affiliated with or endorsed by the brands or manufacturers. Package images document appearance and are not medication advice.
