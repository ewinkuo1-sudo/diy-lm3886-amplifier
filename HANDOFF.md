# 接班進度

更新：2026-12-01（整理版。11/20–12/01 逐步追加的長段落已原樣搬到 [CHANGELOG.md](CHANGELOG.md)；10 月以前的設計過程也在那裡）。

使用者指定**內建供電、純後級，外接現有 DAC 與前級**：Eversolo DAC-Z10（RCA 2.5 Vrms／0 dBFS），音量由 Z10 控制，本機固定增益約 20 倍。目標喇叭 **Usher Be-718**（標稱 8 Ω、實測低中音 >6 Ω、約 85 dB），匹配估算在 [docs/01](docs/01-設計規格.md)。

## 現況（2026-12-01）

**機器已組好、已通電、已出聲。還沒接 Z10 與 Be-718 正式試聽，還沒量溫升。**

- **實機組成**：放大板 V0.6.1 ×2、電源板 V0.6.1、環形變壓器（2×22 V＋12 V，約 197 VA）、現成 UPC1237 喇叭保護板、舊 SHENG-LIN 鐵殼、散熱片 176×33×60 ×2 放殼內、IC 用雲母片＋散熱膏＋絕緣套鎖散熱片。實際擺位是變壓器＋電源板在左、兩片放大板在右面對面，**和 [docs/17](docs/17-舊鐵殼配置v0.1.md) 的規劃圖不同**，講位置要看 `docs/photos/20261201-internal-wiring*.jpg`。
- **實測數字**全部在 [docs/19](docs/19-實機量測紀錄.md)：電源約 33 V、輸出 DC 1 mV／6 mV、輸入短路時喇叭端 AC 0.1 mV（電錶底噪）。
- **哼聲已解決（12/01）**：原因是電源板 V0.6.1 的佈線缺陷，兩個輸出端子的地取自不同點（J203.2 接 C201 負腳、J204.2 接 C203 接地腳），中間銅箔有整流充電電流，兩片放大板的地相差 AC 1.3 mV；左右 RCA 外層在訊源端相連就形成迴路，喇叭端 12 mV。改線（J204 的地線改焊 C201 負腳，保護板地線改鎖 J204 中間孔）後地差 0.0 mV、喇叭端 0.2 mV。圖文報告 [docs/18](docs/18-哼聲排查報告_20261201.pdf)。實機線色不一致（J204 的地線是紅色），**認孔位不認顏色**。
- **12/01 意外**：關機後（電容仍有電）表棒把左聲道 IC 第 3、4 腳短路，有火花。放電後量輸出↔V− 1.83 MΩ，沒燒穿；**開機後的複查還沒做**。
- **沒採用的方案**（檔案都保留）：自製 CTRL／MAINS 板（`electrical/control-v01`、`mains-v01`、`pcb/ctrl-layout-v06`、`mains-layout-v06`，10/25 改買現成板後擱置）、弘宙 102 機殼、BZ4312A2 機殼、3D 列印機殼 v0.1／v0.2（docs/15、16）、V0.5.2 合板（分支 `v052-layout`）。

## 不確定、要使用者看一眼機器的

repo 裡查不到紀錄，不代表沒做：

- ~~機殼接地線接了沒~~ → **2026-12-01 使用者回報：電源座地腳已接到機殼。** 12/01 晚量過：插頭圓腳↔機殼通、扁腳↔機殼不通。IC 背板↔散熱片蜂鳴檔不嗶（12/01 晚）。上蓋、散熱片對機殼的導通還沒量。訊號地到機殼的單點連接 12/01 晚已接（保護板地端子→電源座地腳，16AWG；docs/19 §3），接後底噪要耳朵貼喇叭才聽得到。使用者家中插座沒有接地。
- 一次側保險絲有沒有裝、幾安培。11/24 記後板「T5AL FUSE」孔是空的；接線圖 `docs/diagrams/mains_wiring_iec_v01.png` 畫的是電源座自帶保險絲座。
- 軟啟動板有沒有裝。
- 照片右上一條細綠線線頭懸空，用途不明。

## 下一步（依順序）

1. **安全與複查**（都是量測，照 [docs/19](docs/19-實機量測紀錄.md) §5 的 1–6 項）：左聲道開機 DC／AC／溫度、IC 背板對散熱片不導通、9 V 電池測保護板直流切斷、機殼接地導通、正負軌電壓。量到的數字加進 docs/19。
2. **固定改線**：C201 負腳上那個飛線焊點用束線或矽膠固定，不要讓它靠焊點受力。
3. **接 Z10＋Be-718 試聽**：從 Z10 最低音量開始，確認沒有哼聲、開關機沒有爆音。Z10 的音量直通（passthrough）要關。
4. **溫升**：正常音量 30 分鐘，記散熱片、變壓器、機內溫度；確認上蓋有沒有通風孔。docs/19 §6 的重算顯示連續正弦最壞情況下 8 Ω 約 123 °C、6 Ω 會超過 125 °C，前提都沒實測。
5. **變壓器帶載電壓**、哼聲頻率、電感感值等次要量測。
6. **下一版板子（V0.7，還沒開始）**：清單見下節。

## 下一版要改的（V0.7 清單）

電源板：

- 兩聲道的地從**同一個星形點**出線，不能分別取自正、負電容組。現行定義在 `tools/pcb_layout_v06.py` 電源板 GND 路徑（`output-ground` 兩條）。
- 固定孔 H3 離 22 Vac 走線只有 3.2 mm，加大。
- 加一個「訊號地→機殼」的接點（docs/17 第 4 點暫定 10 Ω 並聯 100 nF）。

放大板：

- 現在是整面接地，輸入地無法單獨隔開。在輸入地與電源地之間加一顆 10 Ω。
- 輸入端加一顆小電容擋射頻（原理圖目前沒有）。
- 固定孔離接地鋪銅只有 1.85 mm，金屬銅柱壓上去只隔防焊漆，加大。
- 右聲道另出鏡像板（現在是同一片轉 180°，輸入端子落在前側，輸入線要繞機內）。
- 輸入隔直（3.15 Hz）與回授（3.39 Hz）兩個低頻轉折太近，把回授那顆的轉折再壓低。
- 絲印：J1／J2 極性、JP1（RUN）說明、零件值。
- IC 幾何、C2 站立腳距當初是照型錄與假設畫的，實物已焊上去能用；改版前拿空板與實物核一次。

## 環境注意（這台 Windows）

- **KiCad 10.0.6 有裝但不在 PATH**：`%LOCALAPPDATA%\Programs\KiCad\10.0\bin\` 有 `kicad-cli.exe` 與內建 `python.exe`（可 import pcbnew）。沒有 `pdftoppm`，`rebuild.py` 會停在那一步，用 PyMuPDF 轉 PNG 代替並手動照 `rebuild.py` 的步驟跑。
- **行尾**：工作樹是 `autocrlf=true`，repo 是 LF。重建板檔一律另開 `git clone -c core.autocrlf=false` 的工作樹（放 scratchpad），改完 commit → push → 回這個 repo `git merge --ff-only`。雜湊綁定檔（`verification.json`、`sources.json`、`drc-provenance`）一律 LF 正規化後再算。
- **Python**：PyMuPDF、Pillow、pyvista、trimesh 只在 3.13，圖表腳本用 `py -3.13 -X utf8`。PyMuPDF 轉 SVG 不支援巢狀 `<svg viewBox>` 與 `clip-path`。
- `verify_pcb_v0x.py` 需要 `electrical/netlist.xml`／`psu-netlist.xml`，由 `kicad-cli sch export netlist` 匯出且不入版控。
- 板檔生成器會重寫 `pcb/DraftV03.pretty` 的 UUID，跑完要 `git checkout -- pcb/DraftV03.pretty`。
- `docs/02` 由 `tools/power_budget.py` 產生、`electrical/validation.md` 由 `tools/rebuild.py` 產生，不要手改。

## 現行板的重建流程（V0.6.1）

改擺位改 `tools/pcb_layout_v06.py`，改線寬改 `tools/pcb_layout_v061.py`：

```
# 在 LF 工作樹，PATH 已加 KiCad bin
kicad-cli sch export netlist -o electrical/netlist.xml     electrical/lm3886-v01.kicad_sch
kicad-cli sch export netlist -o electrical/psu-netlist.xml electrical/internal-psu-v02.kicad_sch
<KiCad python> tools/build_pcb_v061.py
kicad-cli pcb drc --format json --exit-code-violations -o pcb/mono-v061-drc.json pcb/mono-layout-v061.kicad_pcb
kicad-cli pcb drc --format json --exit-code-violations -o pcb/psu-v061-drc.json  pcb/psu-layout-v061.kicad_pcb
py -3.13 -X utf8 tools/verify_pcb_v061.py
py -3.13 -X utf8 tools/render_pcb_v061.py
py -3.13 -X utf8 tools/analyze_pcb_v061.py
git checkout -- pcb/DraftV03.pretty
```

電路改動：改生成器 `tools/build_schematic.py`／`build_power_supply.py` → `python3 tools/rebuild.py`。

## 已知的文件落差

- `electrical/bom-draft.csv`、`psu-bom-draft.csv` 的封裝欄是空的，整流橋還寫「TBD」；實際用料看 [docs/00](docs/00-採購總表.md) 與 `pcb/*-v061-footprints.csv`。
- `electrical/validation.md` 的「內建電源次級圖」有新舊兩段（15 件是舊的，22 件是現行）。
- [docs/02](docs/02-功率與散熱估算.md) 的散熱前提（0.4 °C/W）不是實機條件，實機重算在 docs/19 §6。
- `tools/` 有 v03–v051 的歷史腳本約 56 支、`pcb/` 根目錄六個版本的板檔混放，還沒歸檔（歸檔會動到很多相對路徑，要另外排時間做）。
- `pcb/inspection-*` 只做到 V0.5.1，V0.6.1 沒有看圖資料。

## 分支

- `main`：現行。
- `v052-layout`：未採用的 V0.5.2 合板候選，保留參考，不併入。
- `v061-layout`：已併入 main（本機與遠端都還留著，可刪）。
- `origin/v04-layout`、`origin/v05-layout`、`origin/v051-psu-gbj`：都已併入 main，只剩遠端分支。
