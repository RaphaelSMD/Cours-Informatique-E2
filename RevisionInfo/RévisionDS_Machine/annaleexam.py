import datetime
import calendar

class Date:
    Jours = ["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]
    Mois = ["Janvier","Février","Mars","Avril","Mai","Juin","Juillet","Aout","Septembre","Octobre","Novembre","Décembre"]

    def __init__(self, jour=None, mois=None, année=None):
        if jour is None and mois is None and année is None:
            auj = datetime.date.today()
            jour, mois, année = auj.day, auj.month, auj.year

        self.année = année
        self.mois = mois
        self.jour_mois = jour
        self.jour_semaine = Date.Jours[datetime.date(année, mois, jour).weekday()]

    # Avancer la date d'un nombre de jours
    def avancer_jours(self, nb_jours):
        d = datetime.date(self.année, self.mois, self.jour_mois)
        d += datetime.timedelta(days=nb_jours)
        self.année, self.mois, self.jour_mois = d.year, d.month, d.day
        self.jour_semaine = Date.Jours[d.weekday()]

    # Avancer la date d'un nombre de mois
    def avancer_mois(self, nb_mois):
        total = (self.mois - 1) + nb_mois
        self.année += total // 12
        self.mois = total % 12 + 1
        dernier_jour = calendar.monthrange(self.année, self.mois)[1]
        self.jour_mois = min(self.jour_mois, dernier_jour)
        self.jour_semaine = Date.Jours[
            datetime.date(self.année, self.mois, self.jour_mois).weekday()]

    # Chaîne longue : lundi 5 décembre 2016
    def chaine_longue(self):
        return f"{self.jour_semaine} {self.jour_mois} {Date.Mois[self.mois - 1]} {self.année}"

    # Chaîne courte : 05/12/2016
    def chaine_courte(self):
        return f"{self.jour_mois:02d}/{self.mois:02d}/{self.année}"

    # Comparaison : -1 si self est antérieure, 0 si égales, 1 si postérieure
    def comparer(self, autre):
        a = (self.année, self.mois, self.jour_mois)
        b = (autre.année, autre.mois, autre.jour_mois)
        if a < b:
            return -1
        if a > b:
            return 1
        return 0


# ---------- Script de test ----------
if __name__ == "__main__":
    d1 = Date(5, 12, 2016)
    print(d1.chaine_longue())   # lundi 5 décembre 2016
    print(d1.chaine_courte())   # 05/12/2016

    d2 = Date()
    print(d2.chaine_longue())   # date du jour

    d1.avancer_jours(30)
    print(d1.chaine_courte())   # 04/01/2017

    d1.avancer_mois(2)
    print(d1.chaine_courte())   # 04/03/2017

    print(d1.comparer(d2))      # -1 (d1 est antérieure à d2)