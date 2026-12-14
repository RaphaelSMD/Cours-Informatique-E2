import datetime

class Heure :
    def __init__(self, heures = None, minutes = None, secondes = None, fuseau = "CET"):
        if heures is None and minutes is None and secondes is None :
            maintenant = datetime.datetime.now()
            self.heures = maintenant.hour
            self.minutes = maintenant.minute
            self.secondes = maintenant.second
        else :
            if not (0 <= heures <= 23 and 0 <= minutes <= 59 and 0 <= secondes <= 59):
                raise ValueError ("Heure invalide (0-23h, 0-59min, 0-59s);")
            self.heures = heures
            self.minutes = minutes
            self.secondes = secondes

        self.fuseau = fuseau

    def avancer_secondes(self, nb_secondes):
        total_sec = self.heures * 3600 + self.minutes * 60 + self.secondes + nb_secondes
        total_sec = total_sec % 86400
        self.heures = total_sec // 3600
        reste = total_sec % 3600
        self.minutes = reste // 60
        self.secondes = reste % 60

    def avancer_minutes(self, nb_minutes):
        self.avancer_secondes(nb_minutes * 60)

    def __str__(self):
        return f"{self.heures:02d}:{self.minutes:02d}:{self.secondes:02d}"

    def format_long(self):
        return (f"{self.heures:02d} heures {self.minutes:02d} minutes " f"et {self.secondes:02d} secondes ({self.fuseau})")

    def __eq__(self, autre):
        return (self.heures, self.minutes, self.secondes)==(autre.heures, autre.minutes, autre.secondes)

    def __lt__(self,autre):
                return (self.heures, self.minutes, self.secondes)<(autre.heures, autre.minutes, autre.secondes)

    def __le__(self, autre):
                 return (self.heures, self.minutes, self.secondes)<=(autre.heures, autre.minutes, autre.secondes)

if __name__ == "__main__":
     h1=Heure(23,58,30, "CET")
     print("Heure initial (courte) : ", h1)
     print("Heure initial (longue) : ", h1.format_long())

     h1.avancer_secondes(120)
     print("Après +120 secondes :", h1)

     h1.avancer_minutes(75)
     print("Après +75 minutes", h1)

     h_actuelle = Heure()
     print("Heure courante : ", h_actuelle.format_long())

     h2=Heure(10,0,0)
     h3=Heure(18,30,0)
     print("10:00:00 < 18:30:00 ?   :", h2 < h3) 
     print("10:00:00 == 18:30:00 ?  :", h2 == h3)