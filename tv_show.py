# main program
from tv import TV

def main():
    # object creation
    tv = TV()

    # object usage
    tv.show_status()   # TV is off
    tv.turn_on()
    tv.show_status()   # TV is on

    tv.set_channel(5) # 5 Channel 
    tv.show_status()

    tv.turn_off()
    tv.show_status()   # TV is off


if __name__ == "__main__":
    main()