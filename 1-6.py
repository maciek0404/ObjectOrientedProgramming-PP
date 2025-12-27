class Phone():
    def __init__(self):
        self.is_on = False
        self.is_locked = True
        self.battery_level = 50  # percentage

    def turn_on(self):
        self.is_on = True
        self.is_locked = True
        print("Phone is turned on.")

    def unlock(self):
        if self.is_on:
            self.is_locked = False
            print("Phone is unlocked.")
        else:
            print("Phone is off.")

    def lock(self):
        self.is_locked = True
        print("Phone is locked.")

    def make_call(self, number):
        if self.is_on and not self.is_locked:
            print(f"Calling {number}...")
            self.battery_level -= 5
        else:
            print("Cannot make a call. Phone is off or locked.")

    def charge(self):
        self.battery_level = 100
        print("Phone is fully charged.")

    def display_status(self):
        print("\nPHONE STATUS")
        print("------------")
        print(f"Power on: {self.is_on}")
        print(f"Locked: {self.is_locked}")
        print(f"Battery level: {self.battery_level}%")


phone = Phone()

phone.turn_on()
phone.unlock()
phone.make_call("123-456-789")
phone.charge()
phone.lock()

phone.display_status()
