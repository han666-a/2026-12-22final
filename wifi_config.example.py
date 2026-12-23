"""ESP32 Wi-Fi 與 MQTT 設定範本（請複製為 wifi_config.py 並填入實際帳密；勿上傳至 GitHub）。"""

WIFI_SSID = "YOUR_WIFI_SSID"
WIFI_PASS = "YOUR_WIFI_PASSWORD"

BROKER_ADDR = "mqtt.clearsky.idv.tw"
BROKER_PORT = 1883
MQTT_USER = "YOUR_MQTT_USER"
MQTT_PW = "YOUR_MQTT_PASSWORD"
CLIENT_ID = b"D1546586"

TOPIC_DATA = b"D1546586/aita/esp32/parking/distance"
TOPIC_CMD = b"D1546586/aita/esp32/parking/cmd"
