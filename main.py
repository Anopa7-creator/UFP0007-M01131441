from laptop import Laptop
from arduino_kit import ArduinoKit

laptop1 = Laptop(1, "Dell Laptop")
arduino1 = ArduinoKit(2, "Arduino Starter Kit")
equipment_list = [laptop1, arduino1]

for equipment in equipment_list:
    equipment.display_info()

