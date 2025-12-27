from tv import TV

def main():
    tv = TV()


    channels = ["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"]
    tv.set_channels(channels)

    tv.show_status()   
    tv.turn_on()
    tv.show_status()   

    tv.show_channels()

    tv.set_channel(3)
    tv.volume_up()



    tv.show_status()
    tv.volume_down()
    tv.turn_on()
    tv.show_status()



if __name__ == "__main__":
    main()
