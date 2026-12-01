# LM3886 DIY AB 類立體聲後級

用兩顆 LM3886T 製作**內建電源的雙聲道純後級**，搭配使用者現有的 **Eversolo DAC-Z10（DAC＋前級）**。訊號路徑為 **DAC-Z10 RCA 前級輸出 → 本後級 → 喇叭**，音量與訊源選擇由 Z10 負責。本機採固定增益。

這是第三個獨立擴大機專案，可與 [TPA3255 練習機](https://github.com/ewinkuo1-sudo/diy-tpa3255-amplifier) 及 [Purifi 主力機](https://github.com/ewinkuo1-sudo/diy-purifi-amplifier) 比較架構與製作經驗。

![單聲道完整接線圖（放大與電源電路自 V0.4 起未變，適用現行 V0.6.1）](docs/diagrams/lm3886_full_v04.png)

## 目前狀態（2026-12-01）

**機器已組好、已通電、已出聲；還沒接 Z10 與 Be-718 正式試聽，還沒量溫升。**

- **實機**：放大板 V0.6.1 ×2（90×80）、電源板 V0.6.1（92×120，4×10,000 µF／63 V、GBJ2510 ×2）、環形變壓器 2×22 V＋12 V（約 197 VA）、現成 UPC1237 喇叭保護板、舊 SHENG-LIN 鐵殼、散熱片 176×33×60 ×2 放殼內。板子 2026-10-08 送嘉立創（[送製檔](pcb/fab-20261008/README.md)），11/20 焊好，11/30 首次通電。
- **實測**（全部數字在 [docs/19 實機量測紀錄](docs/19-實機量測紀錄.md)）：電源約 33 V；輸出 DC 1 mV／6 mV；輸入短路時喇叭端交流 0.1 mV（電錶底噪）。
- **哼聲已解決（12/01）**：電源板 V0.6.1 兩個輸出端子的地取自不同點，兩片放大板的地差 1.3 mV，兩條 RCA 都插時喇叭端 12 mV；改線後 0.2 mV。這是佈線缺陷，**電源板送製檔不要再用**，下一版要改。報告：[docs/18](docs/18-哼聲排查報告_20261201.pdf)。
- **還沒做**：左聲道短路意外後的開機複查、保護板直流切斷實測、機殼接地確認、Z10＋Be-718 試聽、溫升。順序見 [HANDOFF](HANDOFF.md)。
- **散熱是目前最大的未知**：實機條件（約 ±33 V、散熱片估 1.2 °C/W、放殼內）重算，連續正弦最壞情況 8 Ω 約 123 °C、6 Ω 超過 125 °C；聽音樂遠低於此，但前提都沒實測（docs/19 §6）。
- **沒採用的方案**（檔案保留）：自製控制板 CTRL／市電板 MAINS（改買現成板）、弘宙 102 與 BZ4312A2 機殼、3D 列印機殼 v0.1／v0.2（docs/15、16）、V0.5.2 合板。設計過程見 [CHANGELOG](CHANGELOG.md)。
- **已付** NT$4,821（變壓器、被動元件、LM3886T ×4）＋嘉立創 US$12.87；其餘零星採購見[採購總表](docs/00-採購總表.md)。

**要買零件看 [採購總表](docs/00-採購總表.md)**（已買／未買兩張表＋購買順序）。**要接手看 [HANDOFF.md](HANDOFF.md)**。**歷史逐日紀錄看 [CHANGELOG.md](CHANGELOG.md)**。

## 系統方塊

```mermaid
flowchart LR
    PRE[DAC-Z10\nDAC＋前級／音量控制]
    subgraph AMP[LM3886 純後級機殼]
        IN[RCA 輸入] --> C[兩顆 LM3886T 功率級]
        C --> D[輸出穩定網路]
        D --> REL[喇叭保護／繼電器\n現成 UPC1237 板]
        AC[AC 入口／保險絲／開關] --> SS[軟啟動板\n現成品，是否已裝未確認]
        SS --> T[隔離環形變壓器]
        T --> PSU[雙橋整流／濾波]
        PSU --> C
        JP[JP1 跳線\n解除靜音] -. 控制 .-> C
    end
    PRE --> IN
    REL --> SPK[喇叭]
```

## 設計重點

| 項目 | 目前選擇／待驗證 |
|---|---|
| 功率級 | LM3886T ×2，非橋接、非並聯；已訂拆機品，/NOPB 未確認 |
| 輸出目標 | 每聲道約 30～40W／8Ω 探索範圍，額定待實測 |
| 電源 | 雙 22 Vac＋單 12 Vac 環形變壓器（約 197 VA）、雙橋整流、每軌 20,000 µF；實測約 ±33 V（空載，帶載未量） |
| 增益 | IC 中頻閉迴路 21 倍；含輸入串阻後約 20.09 倍 |
| 輸入 | DAC-Z10 RCA 前級輸出；後級 40W 約需 0.89Vrms，音量由 Z10 控制 |
| 靜音／保護 | 放大板 JP1 跳線解除靜音；喇叭保護用現成 UPC1237 板（12 V 繞組供電；開機延遲、直流偵測，直流切斷尚未實測）。自製 CTRL 板草稿已擱置 |
| 散熱 | T 封裝（背板＝V−，雲母片＋絕緣套）；實機散熱片 176×33×60 ×2 放殼內，估約 1.2 °C/W（未實測）。8 Ω 連續正弦需 ≤1.2、6 Ω 需 ≤0.65 °C/W；溫升待量 |
| 本版負載 | 8Ω 非感性假負載；目標喇叭 Usher Be-718（標稱 8Ω、低中音實測 >6Ω、靈敏度實測約 85dB），匹配估算見 [01](docs/01-設計規格.md)「目標喇叭」節；真實喇叭需另外驗證 |

TI 列出 ±35V、8Ω 下 50W 的元件性能條件；這不是本機實測規格。[原廠資料](https://www.ti.com/product/LM3886)

## 文件

| 文件 | 內容 |
|---|---|
| [採購總表](docs/00-採購總表.md) | **採購單一入口**：已買／未買、購買順序、商品連結 |
| [設計規格](docs/01-設計規格.md) | 電路、接地、Z10 介面與保護邊界 |
| [功率與散熱估算](docs/02-功率與散熱估算.md) | 可重算的數字、公式與假設 |
| [上電與驗收](docs/04-上電與驗收.md) | 從低電壓到雙聲道功率測試（計畫） |
| [實機量測紀錄](docs/19-實機量測紀錄.md) | **實際量到的數字**、還沒量的項目、實機條件下的散熱重算 |
| [哼聲排查報告](docs/18-哼聲排查報告_20261201.pdf) | 2026-12-01 哼聲原因、改線與前後數字 |
| [舊鐵殼配置](docs/17-舊鐵殼配置v0.1.md) | 實際使用的機殼（規劃圖；實機擺位不同，以照片為準） |
| [內建電源與機構](docs/05-內建電源與機構.md) | 變壓器、整流、接地、機殼分區與電源估算 |
| [喇叭保護與啟停設計計畫](docs/13-喇叭保護與啟停設計計畫.md) | V0.4 需求：保護、延遲、DC 偵測與啟停方案 |
| [V0.4 控制與保護板設計草案](docs/14-V0.4-控制與保護板設計草案.md) | 控制板架構、啟停時序、與現有板介面、繼電器篩選、軟啟動與輔助電源計算；開頭狀態列記 2026-10-01 的選型決定與原理圖／PCB V0.6 偏離之處 |
| [控制板原理圖 CTRL](electrical/preview/control-v01.png)／[市電板 MAINS](electrical/preview/mains-v01.png) | 2026-10-01 第一版（生成器 `tools/build_control_board.py`，ERC 0）；[CTRL PDF](electrical/preview/control-v01.pdf)、[MAINS PDF](electrical/preview/mains-v01.pdf) |
| [導讀圖索引](docs/diagrams/README.md) | 單聲道完整接線圖（放大板＋電源板全部畫出）與五張中文導讀圖 |
| [BOM 草案](electrical/bom-draft.csv) | 由 KiCad netlist 匯出，含選型條件 |
| [驗證紀錄](electrical/validation.md) | ERC、網路核對與未驗證事項 |
| [原理圖說明](electrical/README.md) | 放大板與電源次級 KiCad 圖、看圖與重建方式 |
| [PCB](pcb/README.md) | **現行五板：放大板 V0.6.1 90×80 ×2、電源板 V0.6.1 92×120（V0.6 擺位＋加寬走線）、CTRL V0.6 70×120、MAINS V0.6 70×100，皆 DRC 0**；V0.6 放大板／電源板、V0.5.1／V0.5／V0.4／V0.3 歷史：板檔、DRC、審查結論與載流計算表 |
| [機箱 3D 配置](docs/diagrams/chassis_102_v06_3d.png) | **未採用的候選**：弘宙 102 內部等角＋俯視（`tools/draw_chassis_scene_v06.py`，pyvista；CTRL／MAINS 為真板 3D，放大板與電源板為 V0.6 目標外形示意） |
| [PCB 看圖資料](pcb/inspection-v051/README.md) | V0.5.1（放大板 D＋電源板）正反面銅箔、組裝、3D 預覽與零件核對表；[V0.5](pcb/inspection-v05/README.md)／[V0.4](pcb/inspection-v04/README.md)／[V0.3](pcb/inspection-v03/README.md) 版保留 |
| [工具說明](tools/README.md) | 各腳本用途與執行順序 |
| [接班進度](HANDOFF.md) | 現況與下一階段工作 |
| [變更紀錄](CHANGELOG.md) | 逐日進度歷史 |

## 電路圖與 PCB 預覽

![LM3886 放大板電路草案](electrical/preview/lm3886-v01.png)

[放大板 PDF](electrical/preview/lm3886-v01.pdf) · [KiCad 原理圖](electrical/lm3886-v01.kicad_sch)

![內建電源次級整流濾波草案](electrical/preview/internal-psu-v02.png)

[電源 PDF](electrical/preview/internal-psu-v02.pdf) · [電源 BOM](electrical/psu-bom-draft.csv)

![控制／保護板 CTRL 原理圖 V0.6 第一版](electrical/preview/control-v01.png)

![市電板 MAINS 原理圖 V0.6 第一版](electrical/preview/mains-v01.png)

![PCB 現行五板：放大板 V0.6.1 90×80 ×2、電源板 V0.6.1 92×120、控制板 V0.6 70×120、市電板 V0.6 70×100](pcb/preview/system-layout-v061.png)

![未採用的候選：弘宙 102 機箱內部 3D 配置（實機用舊鐵殼，見 docs/17 與 docs/photos；V0.6 五板；V0.6.1 外形、零件與擺位相同，3D 不變）](docs/diagrams/chassis_102_v06_3d.png)

## 重建與下一步

原理圖重建需要 Python 3、KiCad 10 CLI、Poppler 的 `pdftoppm`；PCB、圖表與機殼腳本另需 KiCad 內建 Python、PyMuPDF、Pillow、pyvista 等（見 [tools/README](tools/README.md) 與 HANDOFF「環境注意」）：

```sh
python3 tools/rebuild.py
```

`rebuild.py` 目前只重建放大板與電源次級原理圖；控制板與市電板（`tools/build_control_board.py`）和所有 PCB 腳本要手動跑，順序見 [tools/README](tools/README.md)。

下一步（詳見 [HANDOFF](HANDOFF.md)）：完成安全複查量測 → 接 Z10 與 Be-718 試聽 → 量溫升 → 整理下一版（V0.7）要改的接地與佈線。

PDF 重製：先執行 `python3 tools/rebuild.py`，再以安裝 reportlab／pypdf 的 Python 執行 `tools/build_project_pdf.py`；非 Windows 環境需設定 `LM3886_FONT` 指向 CJK TrueType 字型。產物在 `output/`，不入版控。
