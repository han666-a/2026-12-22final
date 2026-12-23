# MQTT Topic 規劃表

- **Broker**：`mqtt.clearsky.idv.tw`
- **Port**：`1883`
- **Client ID**：`b"D1546586"`

| Topic | 方向 | Payload 範例 | QoS | Retain | 說明 |
| --- | --- | --- | :---: | :---: | --- |
| `D1546586/aita/esp32/parking/distance` | ESP32 → Broker | `{"distance": 59.6, "level": "SAFE", "muted": false}` | 0 | 否 | 每 0.8 秒上報一次距離與燈號狀態 |
| `D1546586/aita/esp32/parking/cmd` | Dashboard → ESP32 | `mute_on` / `mute_off` | 0 | 否 | 遠端靜音控制開關（更新 `muted` 旗標） |

## 距離分級門檻
- **SAFE（綠燈）**：`distance > 30` cm
- **WARNING（黃燈）**：`15 <= distance <= 30` cm
- **DANGER（紅燈）**：`distance < 15` cm
- **ERROR（藍燈）**：感測逾時或超距（`None`）
