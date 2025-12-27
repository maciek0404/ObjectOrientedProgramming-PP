from ebook import Ebook

def main():
    ebk = Ebook("Wiedźmin", "Andrzej Sapkowski", 320)

    ebk.open()
    ebk.status()

    ebk.next()
    ebk.next()
    ebk.next()

    ebk.status()

    ebk.close()

    ebk.next()
    ebk.prev()







if __name__ == "__main__":
    main()