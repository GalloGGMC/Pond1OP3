from machine import Pin,ADC
import time

pot = ADC(Pin(28))
but = Pin(16,Pin.IN,Pin.PULL_UP)

while True:
    if but.value() == 0:
        value = int(round(pot.read_u16()/65535 * 100,0))
        print(f"{value}")
    time.sleep(0.5)