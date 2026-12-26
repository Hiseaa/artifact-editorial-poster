# Artifact Editorial Poster · 器物纸志

**Version 1.0**

[中文](#中文说明) · [English](#english)

---

## 中文说明

**器物纸志（Artifact Editorial Poster）** 是一项面向博物馆、展览与文化遗产影像的 Codex Skill。它能够从文物照片或用户提供的文物名称出发，完成文物识别、资料检索、照片优化、视觉提炼和编辑海报制作。

它不会套用固定的“古风”模板，而是根据文物自身的时代、地域、材质、轮廓、纹样和功能，生成与对象相协调的背景、边缘过渡、装饰图形及标题简笔画。

### 功能特点

- **文物识别与确认**  
  读取造型、材质、纹样、铭文、展签和馆藏线索；也支持用户直接提供文物名称。

- **权威资料检索**  
  优先核对博物馆馆藏记录、文化遗产机构、考古报告及其他可靠来源。

- **数字信息排版**  
  在资料可靠时加入年代、尺寸、重量、材质、收藏机构和登记编号等信息。

- **文物照片优化**  
  改善曝光、白平衡、暗部层次和局部对比度，减少展柜反光、环境干扰及无关背景。

- **保持文物真实性**  
  尽量保留文物的真实轮廓、材质、锈蚀、残损、修复痕迹和可见纹样，不进行无依据的细节重建。

- **文物专属视觉设计**  
  背景色、图形、线条和装饰从文物自身特征中提取，不使用与对象无关的通用文化装饰。

- **自然的边缘过渡**  
  使用源自文物纹样、材质或轮廓的颗粒、线条和局部溶解效果，使文物照片自然融入版面。

- **标题简笔画**  
  在文物名称旁生成由真实轮廓或关键细节提炼而成的专属线描图形。

- **中英双语排版**  
  支持中文、英文和中英双语海报，可使用英文名称、品类名称和微型文字丰富编辑设计。

- **准确的文字输出**  
  默认不在海报中加入识别依据、识别置信度、页码、虚构馆藏章、二维码或无意义编号。

### 安装

从仓库复制 [artifact-editorial-poster](./artifact-editorial-poster/) 文件夹，或解压 [技能压缩包](./Artifact-Editorial-Poster-器物纸志-v1.0.zip) 取得同名文件夹。将整个文件夹放进目标项目的 `.agents/skills/` 中，保留 `agents/`、`references/` 和 `scripts/`。只需安装一份。

确认入口为 `.agents/skills/artifact-editorial-poster/SKILL.md`。在项目中打开 Codex，输入 `$` 查找技能。若未显示，请检查文件夹层级并重启 Codex。

资料核验需要联网检索，生成视觉底图需要图像工具。辅助脚本使用 Python 和 Pillow，排版时需提供覆盖目标语言的字体。文末有[脚本示例和测试命令](#local-scripts)。

### 使用方法

安装后，在 Codex 对话中上传文物照片，并调用：

```text
$artifact-editorial-poster
```

#### 自动识别并制作中文海报

```text
使用 $artifact-editorial-poster 识别这件文物并制作中文编辑海报。
请根据文物自身的时代、材质、轮廓和纹样决定背景、边缘过渡和标题简笔画，
不要使用通用文化装饰。
```

#### 使用已知文物名称

```text
使用 $artifact-editorial-poster 处理这张照片。
文物名称是“越王勾践剑”，请核对馆藏资料并制作中文编辑海报。
```

#### 制作中英双语海报

```text
使用 $artifact-editorial-poster 制作中英双语文物海报。
中文为主要信息，英文用于副标题和微型说明。
请加入经过核实的年代、尺寸、材质和收藏机构。
```

#### 保守处理无法确认的文物

```text
使用 $artifact-editorial-poster 制作海报。
如果无法确认具体器名，只使用可靠的品类、材质和时代信息，
不要猜测来源、尺寸或馆藏记录。
```

### 建议提供的素材

为了获得更可靠的结果，建议提供：

- 清晰的文物正面或主要视角照片；
- 展签、馆名、展厅或馆藏编号；
- 文物背面、底部、铭文和局部细节照片；
- 已知文物名称或可能的文物品类；
- 期望的语言、画面比例和使用场景。

### 默认输出

一次完整任务通常包括：

1. 一张高分辨率文物编辑海报；
2. 文物名称或可靠的品类说明；
3. 年代、材质、尺寸和收藏机构等已核实资料；
4. 文物照片优化与视觉设计说明；
5. 可访问的权威资料来源；
6. 必要的不确定信息与照片限制说明。

### 适用范围

适用于青铜器、陶瓷、玉器、金银器、雕塑、织物、服饰、甲胄、兵器、绘画、手稿、宗教造像、考古遗物及其他博物馆或文化遗产对象。

本 Skill 面向编辑展示、博物馆参观记录、文化传播和个人作品整理，不替代专业鉴定、文物保护、修复报告或学术测绘。

---

## English

**Artifact Editorial Poster** is a Codex Skill for transforming museum and heritage-object photographs into researched editorial posters.

Starting from an object photograph or a user-provided name, it can identify or confirm the object, retrieve authoritative records, improve the photograph conservatively, derive an object-specific visual language, and produce Chinese, English, or bilingual editorial layouts.

Instead of applying a generic historical template, the Skill derives its background, graphic elements, edge transitions, and title emblem from the object’s own period, region, material, silhouette, ornament, and function.

### Key features

- **Object identification**  
  Reads form, material, ornament, inscriptions, exhibition labels, and museum clues, while also accepting a user-provided object name.

- **Authoritative research**  
  Prioritizes museum catalogues, heritage institutions, archaeological reports, and other reliable records.

- **Verified numeric information**  
  Includes dates, dimensions, weight, material, holding institution, and accession number when supported by reliable sources.

- **Conservative photo enhancement**  
  Corrects exposure, white balance, shadow detail, and local contrast while reducing reflections, display distractions, and irrelevant backgrounds.

- **Photographic fidelity**  
  Preserves the object’s silhouette, material, patina, wear, damage, restoration evidence, and visible ornament without unsupported reconstruction.

- **Object-derived art direction**  
  Builds the color palette, background, line quality, and graphic field from visible and documented characteristics of the object.

- **Adaptive edge transitions**  
  Uses source-derived particles, lines, patterns, and material textures to integrate the artifact naturally into the editorial background.

- **Custom title emblem**  
  Places a simplified line drawing beside the title, derived from the object’s actual silhouette or a diagnostic detail.

- **Chinese, English, and bilingual typography**  
  Supports multilingual layouts, English subtitles, object-class labels, and editorial microtype.

- **Controlled information design**  
  Omits recognition notes, confidence labels, page numbers, fake museum marks, QR codes, and decorative counters unless explicitly requested.

### Installation

Copy the [skill folder](./artifact-editorial-poster/) from this repository or extract [the skill ZIP](./Artifact-Editorial-Poster-器物纸志-v1.0.zip). Place the entire `artifact-editorial-poster` folder under `.agents/skills/` in your project. Keep `agents/`, `references/` and `scripts/` together. Install just one copy.

Check that `.agents/skills/artifact-editorial-poster/SKILL.md` exists. Open the project in Codex and type `$` to find the skill. If it is missing, check the folder depth and restart Codex.

External verification requires web access. Creating the visual plate requires an image tool. For the Python helpers and font requirements, see [Local scripts](#local-scripts).

### How to use

After installation, upload an artifact photograph in Codex and invoke:

```text
$artifact-editorial-poster
```

#### Identify an unknown object

```text
Use $artifact-editorial-poster to identify this object and create a Chinese editorial poster.
Derive the background, edge transition, and title emblem from the object’s period,
material, silhouette, and ornament. Do not use generic cultural decoration.
```

#### Start from a known object name

```text
Use $artifact-editorial-poster on this photograph.
The object is the Sword of Goujian.
Verify the museum record and create a Chinese editorial poster.
```

#### Create a bilingual poster

```text
Use $artifact-editorial-poster to create a Chinese-English museum poster.
Keep Chinese as the primary language and use English for the subtitle and microtype.
Include the verified date, dimensions, material, and holding institution.
```

#### Use conservative identification

```text
Use $artifact-editorial-poster to create an editorial poster.
If the exact identity cannot be confirmed, use only a defensible object class,
material, and period. Do not invent provenance, dimensions, or museum records.
```

### Recommended inputs

For more reliable results, provide:

- a clear primary view of the object;
- an exhibition label, museum name, gallery, or accession number;
- reverse, underside, inscription, and detail photographs when available;
- a known or possible object name;
- the preferred language, aspect ratio, and intended use.

### Default deliverables

A complete run normally returns:

1. a high-resolution editorial poster;
2. a confirmed object name or defensible object-class description;
3. verified date, material, dimensions, and institutional information;
4. a short explanation of photographic corrections and art direction;
5. links to authoritative sources;
6. important uncertainties or photographic limitations.

### Intended use

Artifact Editorial Poster supports bronzes, ceramics, jade, metalwork, sculpture, textiles, costume, armour, weapons, paintings, manuscripts, religious images, archaeological finds, and other museum or heritage objects.

It is intended for editorial presentation, museum-visit records, cultural communication, and portfolio work. It does not replace professional authentication, conservation assessment, restoration documentation, or scholarly measurement.

---

## Repository contents

```text
.
├── artifact-editorial-poster/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── references/
│   └── scripts/
├── tests/
├── README.md
└── Artifact-Editorial-Poster-器物纸志-v1.0.zip
```

## Local scripts

从技能目录运行以下命令，按实际情况替换示例文件名。脚本已在 Python 3.10 下测试，依赖 Pillow 9.1 或更高版本。文案格式见[排版指南](./artifact-editorial-poster/references/typography-and-copy.md#deterministic-typesetting)。

Run these examples from the skill folder with your own input files. The helpers use Python (tested on 3.10) and Pillow 9.1 or later. See the [copy JSON example](./artifact-editorial-poster/references/typography-and-copy.md#deterministic-typesetting). Choose a font that supports your text. The emblem command needs a grayscale mask or a transparent source image.

```sh
python -m pip install "Pillow>=9.1"
python scripts/inspect_image.py photo.jpg
python scripts/build_title_emblem.py photo.jpg emblem.png --mask mask.png
python scripts/typeset_poster.py plate.png copy.json poster.png --font font.ttf
python scripts/validate_output.py poster.png --copy copy.json
```

在仓库根目录运行离线测试 / Run offline tests from the repository root:

```sh
python -B -m unittest discover -s tests -v
```

## Version

**Artifact Editorial Poster · 器物纸志 1.0**
