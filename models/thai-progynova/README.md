# 泰国补佳乐 / Thai Progynova

药盒外观模型。 / A 3D model of the medicine carton exterior.

## 文件 / Files

| 文件 / File | 用途 / Purpose |
| --- | --- |
| [thai-progynova.glb](thai-progynova.glb) | 仅含药盒，贴图内嵌，可独立预览。 / Carton only, with embedded textures for standalone viewing. |
| [thai-progynova.blend](thai-progynova.blend) | Blender 工程，贴图打包，含相机和灯光。 / Blender project with packed textures, camera and lighting. |
| [preview-front.png](preview-front.png) | 正面预览。 / Front render. |
| [preview-back.png](preview-back.png) | 背面预览。 / Back render. |
| textures/ | 独立贴图。 / Separate texture images. |
| [build_model.py](build_model.py) | 从贴图重建模型与预览。 / Rebuild the model and renders from textures. |
| [verify_model.py](verify_model.py) | 重新导入并验证 GLB。 / Reimport and validate the GLB. |
| [verification.txt](verification.txt) | 自动验证结果。 / Automated verification report. |

## 素材与方向 / Sources and orientation

泰国版补佳乐 Progynova 2 mg。正、背、上、下按原素材标注对应，正背面和底面旋转 90°。缺少左右端面参考，使用素色纸面；正背扫描比例略有差异，背图适配相同盒体。

The Thai-market Progynova 2 mg package. Front, back, top and bottom follow the source labels; front, back and bottom were rotated 90°. Unreferenced left and right end panels use plain paper textures. The back scan has a slightly different aspect ratio and was fitted to the same carton.

## 尺寸与结构 / Dimensions and structure

估算尺寸（宽 × 高 × 厚）：**100 × 75.4 × 33.3 mm**。尺寸依据扫描比例估算，未提供实测标尺。

Estimated dimensions (width × height × depth): **100 × 75.4 × 33.3 mm**. Scale is estimated from scan proportions; no physical measurements were supplied.

模型为带轻微倒角的闭合药盒外观，不含内部药板、纸张厚度结构或可展开盒盖。

The model is a closed carton with subtly beveled edges. It does not include internal blister packs, paperboard thickness or opening flaps.

许可范围见仓库 [README](../../README.md) 和 [第三方权利说明](../../THIRD_PARTY_NOTICES.md)。

See the repository [README](../../README.md) and [third-party notices](../../THIRD_PARTY_NOTICES.md) for licensing scope.
