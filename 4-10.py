class C:
    def __init__(self, punkty):
        self.punkty = punkty

    def m(self, n):
        licznik = 0
        for x, y in self.punkty:
            if x > 0 and y > 0:
                licznik += 1
        return licznik >= n

c = C([[2,3],[1,8],[-6,4],[3,-7]])

print(c.m(2))  
print(c.m(3))  
