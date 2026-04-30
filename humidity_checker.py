import time
import board
import adafruit_dht
from gpiozero import RGBLED
from RPLCD.i2c import CharLCD

class Captor:
    def __init__(self, hum_low, hum_high):
        self.rgb_led = RGBLED(red=25, green=20, blue=21, active_high=False)
        self.rgb_led.color = (0/255, 0/255, 0/255)

        self.display = CharLCD('PCF8574', 0x27)
        self.display.clear()
        self.panic_display_hum = ""

        self.captor = adafruit_dht.DHT11(board.D5)
        self.temperature_c = None
        self.temperature_f = None
        self.humidity = None

        self.low_hum_config = hum_low
        self.high_hum_config = hum_high

    def run(self):
        while True:
            self.captTempHum()
            self.checkSafeHum()
            self.updateDisplay()

    def captTempHum(self):
        try:
            self.temperature_c = self.captor.temperature
            self.temperature_f = self.temperature_c * (9/5) + 32
            self.humidity = self.captor.humidity
            print("Temperature et humidite recalcules")
        except Exception as error:
            print("Temperature et humidite recalcules")
        
        time.sleep(2)

    def updateDisplay(self):
        self.display.clear()

        if (self.temperature_c != None and self.humidity != None):
            self.display.write_string(f"T: {self.temperature_c}C\n\rH: {self.humidity}% {self.panic_display_hum}")
        else:
            self.display.write_string("Aucune valeur\n\rpresentement")

    def checkSafeHum(self):
        if (self.temperature_c != None and self.humidity != None):
            if ((self.humidity > (self.low_hum_config - 10) and self.humidity < self.low_hum_config) or (self.humidity > self.high_hum_config and self.humidity < (self.high_hum_config + 10))):
                self.rgb_led.color = (255/255, 65/255, 0/255)

                if (self.humidity > (self.low_hum_config - 10) and self.humidity < self.low_hum_config):
                    self.panic_display_hum = "BAS"
                else:
                    self.panic_display_hum = "HAUT"

            elif (self.humidity <= (self.low_hum_config - 10) or self.humidity >= (self.high_hum_config + 10)):
                self.rgb_led.color = (255/255, 0/255, 0/255)

                if (self.humidity <= (self.low_hum_config - 10)):
                    self.panic_display_hum = "TROP BAS"
                else:
                    self.panic_display_hum = "TROP HAUT"

            else:
                self.rgb_led.color = (0/255, 0/255, 0/255)

                self.panic_display_hum = ""