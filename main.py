import json
import machine
import time
import urequests
import utils
import socket
from env import SSID, PASSWORD

SERVER_IP = None

def readSensor(sensor_pin):
    active = -1
    value = sensor_pin.value()

    if value >= 0:
        active = value
    return active

def postSensorReading(adderInfo, payload):
    try:
        url = f"http://{adderInfo[0]}:{adderInfo[1]}/reading"
        urequests.post(url, data=json.dumps(payload), headers={"Content-Type": "application/json"}).close()
    except Exception as e:
        return
def createPayload(unit,value):
    return {
        "unit" : unit,
        "value": value,
    }

wlan = utils.connect_wlan(SSID, PASSWORD)

led_pin = machine.Pin("LED", machine.Pin.OUT)

washer_pin = machine.Pin(22, machine.Pin.IN)
dryer_pin = machine.Pin(21, machine.Pin.IN)

host = socket.getaddrinfo('Jblazing', 8080)

while True:
    led_pin.toggle()

    washer_value = readSensor(washer_pin)
    dryer_value = readSensor(dryer_pin)
    if washer_value >= 0:
        payload = createPayload("WASHER",washer_value)
        #postSensorReading(host[0][-1], payload)
    if dryer_value >= 0:
        payload = createPayload("DRYER",dryer_value)
        #postSensorReading(host[-1], payload)
    time.sleep(1)
