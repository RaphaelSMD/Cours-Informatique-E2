class Appareil:
    def __init__(self, marque):
        self.marque = marque
        self.allume = False

    def allumer(self):
        self.allume =True
    def eteindre(self):
        self.allume=False

    def __str__(self):
        etat = "allumé" if self.allume else "éteint"
        return f"{self.marque} ({etat})"

class Telephone(Appareil):
    def __init__(self, marque, batterie=100):
        super().__init__(marque)
        self.batterie=batterie

    def utiliser(self, perte):
        if self.allumer :
            self.batterie -= perte

    def __str__(self):
        return f"Téléphone {super().__str__()} - Batterie : {self.batterie}%"

class Sac:
    def __init__(self):
        self.telephones = []

    def ajouter_tel(self ,tel):
        self.telephones.append(tel)

    def __str__(self):
        texte = "[Contenu du sac]\n"
        for tel in self.telephones :
            texte+= f"{tel}\n"
        return texte

if __name__ == "__main__":
    t1=Telephone("Samsung")
    t2=Telephone("Apple", 60)

    t1.allumer()
    t1.utiliser(20)

    mon_sac = Sac()
    mon_sac.ajouter_tel(t1)
    mon_sac.ajouter_tel(t2)
    print(mon_sac)

    