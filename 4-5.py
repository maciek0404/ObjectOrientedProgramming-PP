from thermometer import Thermometer

def main():
    ther = Thermometer()

    ther.is_on()
    ther.measure()
    ther.display()
    ther.is_off()

if __name__ == "__main__":
    main()