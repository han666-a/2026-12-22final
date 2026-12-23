# 智慧倒車距離輔助與防撞警報系統

115-1 基礎程式設計(一) 期末專題｜學號：D1546586｜姓名：黃涵瑜

## 使用者故事
身為停車新手，我希望在倒車接近障礙物時透過 RGB 燈號即時掌握距離，並在儀表板查看趨勢與切換遠端靜音，因為後照鏡存在視覺死角。

## 硬體與接線（已移除蜂鳴器）
- HC-SR04：TRIG → GPIO 5、ECHO → GPIO 18（5V）
- RGB LED：R → GPIO 25、G → GPIO 26、B → GPIO 27（串接 220Ω 電阻，支援 `COMMON_ANODE` 切換）
- 考量宿舍與展示環境音量，本版已移除蜂鳴器，改以 RGB 四態燈號與 `muted` 狀態旗標驗證。

## MQTT Topic 規劃
- Broker：`mqtt.clearsky.idv.tw:1883`（Client ID：`D1546586`）
- 上報 Topic：`D1546586/aita/esp32/parking/distance`（QoS 0、非 Retain）
- 指令 Topic：`D1546586/aita/esp32/parking/cmd`（QoS 0、非 Retain）

## 檔案結構
- `.gitignore`：排除敏感設定檔 `wifi_config.py` 與虛擬環境
- `README.md`：專題說明、接線表與除錯紀錄
- `docs/topics.md`：MQTT Topic 與 Payload 規格表
- `esp32/main.py`：ESP32 MicroPython 主程式（不含明文帳密）
- `esp32/wifi_config.example.py`：Wi-Fi 與 MQTT 設定範本
- `node-red/flow.json`：匯入用 Node-RED 流程
- `slides/`：期末專題簡報 PDF 與 PPTX

## 遇到的問題與解決
- Topic 前綴不符導致收不到資料：改用學號前綴與 `client_id = b"D1546586"` 後成功累積 1,166 筆訊息。
- Node-RED 殘留舊 DHT11 與卡在「連接中」：清理舊分頁後於 Security 補填帳密並 Deploy。

## 參考資料與 AI 使用聲明
- 參考資料：逢甲大學 115-1 基礎程式設計(一) 期末專題規範、MicroPython `umqtt.simple`、Node-RED Dashboard 文件。
- AI 使用聲明：使用 Google Gemini 協助排查 MQTT Topic 階層、檢查 `flow.json` 問題與規劃簡報；由本人完成實測驗證與修正。
