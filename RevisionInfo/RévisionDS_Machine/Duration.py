class Duration:
    def __init__(self, hours, minutes):
        # Si on reçoit par exemple 1h et 75min (ou 0h et 135min) :
        # On convertit tout en minutes, puis on redécoupe proprement
        total_minutes = hours * 60 + minutes
        self.hours = total_minutes // 60     # Division entière (donne les heures)
        self.minutes = total_minutes % 60    # Reste de la division (donne les minutes)

    def to_minutes(self):
        # Méthode utilitaire interne pour simplifier tous les calculs et comparaisons
        return self.hours * 60 + self.minutes

    def __str__(self):
        # :02d permet d'afficher "05" au lieu de "5" (ex: 02h05)
        return f"{self.hours:02d}h{self.minutes:02d}"

    def __add__(self, other):
        total = self.to_minutes() + other.to_minutes()
        return Duration(0, total)

    def __sub__(self, other):
        total = self.to_minutes() - other.to_minutes()
        if total < 0:
            total = 0  # On évite les durées négatives
        return Duration(0, total)

    def __eq__(self, other):
        return self.to_minutes() == other.to_minutes()

    def __ne__(self, other):
        return self.to_minutes() != other.to_minutes()

    def __lt__(self, other):
        return self.to_minutes() < other.to_minutes()

    def __le__(self, other):
        return self.to_minutes() <= other.to_minutes()

    def __gt__(self, other):
        return self.to_minutes() > other.to_minutes()

    def __ge__(self, other):
        return self.to_minutes() >= other.to_minutes()


if __name__ == "__main__":
    d1 = Duration(1, 45)
    d2 = Duration(0, 80)  # Sera automatiquement converti en 01h20

    print("d1 :", d1)           # 01h45
    print("d2 :", d2)           # 01h20
    print("d1 + d2 :", d1 + d2) # 03h05
    print("d1 - d2 :", d1 - d2) # 00h25

    print("d1 > d2 :", d1 > d2)   # True
    print("d1 == d2 :", d1 == d2) # False
    print("d1 != d2 :", d1 != d2) # True