# app/services/led.py
from gpiozero import LED

# GPIO 17 als uitgang
led = LED(17)

def led_on():
    led.on()

def led_off():
    led.off()

def led_state():
    return 'on' if led.is_lit else 'off'
