class Statistics:
    def __init__(self):
        self.set = []

    def add(self,a):
        self.set.append(a)
    
    def show_numbers(self):
        print("Liczby:", " ".join(str(n) for n in self.set))

    def maximum(self,):
        return max(self.set)
    
    def minimum(self):
        return min(self.set)
    
    def average(self):
       return sum(self.set) / len(self.set)

    def median(self):
        sorted_numbers = sorted(self.set)
        n = len(sorted_numbers)

        if n % 2 == 1:
            return sorted_numbers[n // 2]
        else:
            mid1 = sorted_numbers[n // 2 - 1]
            mid2 = sorted_numbers[n // 2]
            return (mid1 + mid2) / 2

    def print_statistics(self):
        print("Minimum:", self.minimum())
        print("Maksimum:", self.maximum())
        print("Średnia arytmetyczna:", self.average())
        print("Mediana:", self.median())

  


