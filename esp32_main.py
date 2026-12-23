"""ESP32 MicroPython 智慧倒車雷達主程式（HC-SR04 + RGB LED + MQTT）。"""

import time
import network
import ujson
from machine import Pin, time_pulse_us
from umqtt.simple import MQTTClient

try:
    from wifi_config import (
        BROKER_ADDR,
        BROKER_PORT,
        CLIENT_ID,
        MQTT_PW,
        MQTT_USER,
        TOPIC_CMD,
        TOPIC_DATA,
        WIFI_PASS,
        WIFI_SSID,
    )
except ImportError:
    raise RuntimeError(
        "缺少 wifi_config.py：請複製 wifi_config.example.py 為 wifi_config.py 並填入帳密。"
    )

# ---------------- 硬體腳位設定 ----------------
trig = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

COMMON_ANODE = False  # 共陰極=False；共陽極=True
led_r = Pin(25, Pin.OUT)
led_g = Pin(26, Pin.OUT)
led_b = Pin(27, Pin.OUT)

muted = False


def set_rgb(r, g, b):
    """設定 RGB LED 燈號，依共陰／共陽極切換電平。"""
    if COMMON_ANODE:
        led_r.value(0 if r else 1)
        led_g.value(0 if g else 1)
        led_b.value(0 if b else 1)
    else:
        led_r.value(r)
        led_g.value(g)
        led_b.value(b)


def get_distance():
    """以 HC-SR04 測量距離（公分）；逾時或超距回傳 None。"""
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    duration = time_pulse_us(echo, 1, 30000)
    if duration < 0:
        return None
    dist = round((duration * 0.0343) / 2, 1)
    if dist < 2 or dist > 400:
        return None
    return dist


def mqtt_callback(topic, msg):
    """接收 MQTT 遠端靜音控制指令。"""
    global muted
    cmd = msg.decode().strip()
    print("收到指令:", cmd)
    if cmd == "mute_on":
        muted = True
    elif cmd == "mute_off":
        muted = False


def connect_wifi():
    """連線至 Wi-Fi。"""
    station = network.WLAN(network.STA_IF)
    station.active(False)
    time.sleep(0.5)
    station.active(True)
    try:
        station.config(pm=0)
    except Exception:
        pass

    print(f"Connect to {WIFI_SSID} .", end="")
    station.connect(WIFI_SSID, WIFI_PASS)
    for _ in range(30):
        if station.isconnected():
            break
        print(".", end="")
        time.sleep(1)

    if station.isconnected():
        print("\nWi-Fi 連線成功:", station.ifconfig()[0])
    else:
        print(f"\nCan't connect to {WIFI_SSID}")
    return station


def connect_mqtt():
    """連線至 MQTT Broker 並訂閱控制 Topic。"""
    client = MQTTClient(
        CLIENT_ID,
        BROKER_ADDR,
        port=BROKER_PORT,
        keepalive=60,
        user=MQTT_USER,
        password=MQTT_PW,
    )
    client.set_callback(mqtt_callback)
    client.connect()
    client.subscribe(TOPIC_CMD)
    print("MQTT 連線成功並已訂閱:", TOPIC_CMD)
    return client


def main():
    """倒車感測與 MQTT 雙向通訊主迴圈。"""
    station = connect_wifi()
    client = None

    if station.isconnected():
        try:
            client = connect_mqtt()
        except Exception as e:
            print("初次 MQTT 連線失敗:", e)

    print("開始倒車感應...")

    while True:
        try:
            if not station.isconnected():
                station = connect_wifi()
                client = None

            if client is None and station.isconnected():
                client = connect_mqtt()

            if client is not None:
                client.check_msg()

            dist = get_distance()

            if dist is None:
                level = "ERROR"
                set_rgb(0, 0, 1)  # 藍燈：讀取異常
            elif dist < 15:
                level = "DANGER"
                set_rgb(1, 0, 0)  # 紅燈：危險
            elif dist <= 30:
                level = "WARNING"
                set_rgb(1, 1, 0)  # 黃燈：警告
            else:
                level = "SAFE"
                set_rgb(0, 1, 0)  # 綠燈：安全

            payload = ujson.dumps(
                {
                    "distance": dist if dist is not None else -1,
                    "level": level,
                    "muted": muted,
                }
            )

            if client is not None:
                client.publish(TOPIC_DATA, payload.encode())
                print("上傳:", payload)
            else:
                print("離線暫存顯示:", payload)

        except Exception as e:
            print("異常重試:", e)
            client = None
            time.sleep(1)

        time.sleep(0.8)


if __name__ == "__main__":
    main()
