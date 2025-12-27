class C:
    def __init__(self, sektory):
        self.sektory = sektory

    def m1(self, s, n):
        self.sektory[s] = n

    def m2(self, s):
        suma = 0
        for sektor in s:
            if sektor in self.sektory:
                suma += self.sektory[sektor]
        return suma

c = C({"A":120, "D":150, "G":90, "K":110})

c.m1("G", 130)

print(c.m2("GD"))   # 280
print(c.m2("KEJ"))  # 110
