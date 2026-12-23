# 色普龙 / Androcur

药盒外观模型。 / A 3D model of the medicine carton exterior.

## 文件 / Files

| 文件 / File | 用途 / Purpose |
| --- | --- |
| [androcur.glb](androcur.glb) | 仅含药盒，贴图内嵌，可独立预览。 / Carton only, with embedded textures for standalone viewing. |
| [androcur.blend](androcur.blend) | Blender 工程，贴图打包，含相机和灯光。 / Blender project with packed textures, camera and lighting. |
| [preview-front.png](preview-front.png) | 正面预览。 / Front render. |
| [preview-back.png](preview-back.png) | 背面预览。 / Back render. |
| textures/ | 独立贴图。 / Separate texture images. |
| [build_model.py](build_model.py) | 从贴图重建模型与预览。 / Rebuild the model and renders from textures. |
| [verify_model.py](verify_model.py) | 重新导入并验证 GLB。 / Reimport and validate the GLB. |
| [verification.txt](verification.txt) | 自动验证结果。 / Automated verification report. |

## 素材与方向 / Sources and orientation

正、背、上、下使用原图，正面及顶面旋转 90°；缺少左右端面参考，使用素色纸面。

Front, back, top and bottom use supplied images. Front and top were rotated 90°. Unreferenced left and right end panels use plain paper textures.

## 尺寸与结构 / Dimensions and structure

估算尺寸（宽 × 高 × 厚）：**120 × 46.9 × 39 mm**。尺寸依据扫描比例估算，未提供实测标尺。

Estimated dimensions (width × height × depth): **120 × 46.9 × 39 mm**. Scale is estimated from scan proportions; no physical measurements were supplied.

模型为带轻微倒角的闭合药盒外观，不含内部药板、纸张厚度结构或可展开盒盖。

The model is a closed carton with subtly beveled edges. It does not include internal blister packs, paperboard thickness or opening flaps.

许可范围见仓库 [README](../../README.md) 和 [第三方权利说明](../../THIRD_PARTY_NOTICES.md)。

See the repository [README](../../README.md) and [third-party notices](../../THIRD_PARTY_NOTICES.md) for licensing scope.
