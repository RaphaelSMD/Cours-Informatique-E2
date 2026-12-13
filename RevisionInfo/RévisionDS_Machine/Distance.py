class Distance :
    def __init__(self, km, m):
        total_m = km * 1000 + m 
        self.km = total_m // 1000
        self.m = total_m % 1000

    def to_metre(self):
        return self.km * 1000 + self.m

    def __str__(self):
        return f"La distance est de {self.km}km {self.m}m"

    def __add__(self, other):
        total = self.to_metre() + other.to_metre()
        return Distance(0, total)

    def __sub__(self, other):
        total = self.to_metre() - other.to_metre()
        if total < 0:
            total = 0
        return Distance(0, total)

    def __mul__(self, n):
        total = self.to_metre() * n
        return Distance(0, total)

    def __eq__(self, other):
        return self.to_metre() == other.to_metre()

    def __ne__(self, other):
        return self.to_metre() != other.to_metre()

    def __lt__(self, other):
        return self.to_metre() < other.to_metre()

    def __le__(self, other):
        return self.to_metre() <= other.to_metre()

    def __gt__(self, other):
        return self.to_metre() > other.to_metre()

    def __ge__(self, other):
        return self.to_metre() >= other.to_metre()

if __name__ == "__main__":
    d1=Distance(2, 600)
    d2=Distance(1, 1750)
    print(d1)
    print(d2)
    print("d1 = d2 ? : ", d1 == d2)
    print("d1 > d2 ? : ", d1 > d2)
    print("d1 >= d2 ? : ", d1 >= d2)
    print("d1 < d2 ? : ", d1 < d2)
    print("d1 <= d2 ? : ", d1 <= d2)
    print("d1 + d2 : ", d1 + d2)
    print("d1 - d2 : ", d1 - d2)
    print("d1 * 3 : ", d1 * 3)
