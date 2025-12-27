import random

class Thermometer:
    def __init__(self):
        self.on = False
        self.temperature = 0.0
    
    def is_on(self):
        self.on = True
        print("Thermometer is on")

    def is_off(self):
        self.on = False
        print("Thermometer is off")

    def measure(self):
        if not self.on:
            print("Turn on thermometer please")
            return
        else:
            self.temperature = round(random.uniform(34.0, 42.0), 1)

    def display(self):
        if not self.on:
            print("Thermometer is off")
            return
        else:
            if self.temperature >= 37:
                print(f"Temperature: {self.temperature} (fever)")
            else:
                print({self.temperature})

    

    


        