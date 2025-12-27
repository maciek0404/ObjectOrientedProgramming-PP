from stats import Statistics

def main():
    stat = Statistics()
    data = [12, 37, 6, 9, 17]

    for number in data:
        stat.add(number)

    stat.show_numbers()
    stat.print_statistics()

if __name__ == "__main__":
    main()
