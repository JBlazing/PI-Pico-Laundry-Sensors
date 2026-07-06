import time
import network
import machine

def connect_wlan(ssid, password):

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    wlan.connect(ssid, password)

    led_pine = machine.Pin("LED", machine.Pin.OUT)

    led_pine.off()
    max_wait = 10
    while max_wait > 0:
        if wlan.status() < 0 or wlan.status() >= 3:
            break
        max_wait -= 1
        print('Waiting for connection...')

        time.sleep(1)
    if wlan.isconnected():
        led_pine.on()
    else:
        led_pine.off()

    return wlan