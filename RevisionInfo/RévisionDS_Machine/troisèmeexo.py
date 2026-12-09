class Arme:
    def __init__(self, nom, degats):
        self.nom = nom
        self.degats = degats

    def __str__(self):
        return f"{self.nom} (+{self.degats} dégâts)"

class Personnage:
    pv_max=100
    def __init__(self,nom,arme):
        self.nom = nom
        self.arme = arme
        self.pv = Personnage.pv_max

    def est_vivant(self):
        return self.pv > 0

    def attaquer(self,cible):
        cible.pv -= self.arme.degats
        if cible.pv <= 0 :
            cible.pv = 0
        print(f"{self.nom} attaque {cible.nom} avec {self.arme.nom} et inflige {self.arme.degats} dégâts !")

    def soigner(self, soin):
        self.pv += soin
        if self.pv > Personnage.pv_max :
            self.pv = Personnage.pv_max

    def __str__(self):
        return f"{self.nom} : {self.pv}/{Personnage.pv_max} PV [{self.arme}]"

    def __gt__(self,autre_perso):
        return self.pv > autre_perso.pv

if __name__ == "__main__":
    epee=Arme("Epée de fer", 20)
    massue=Arme("Grosse Massue", 35)
    hero = Personnage("Arthur", epee)
    monstre = Personnage("Ogre", massue)
    print(hero)
    print(monstre)
    monstre.attaquer(hero)
    hero.attaquer(monstre)
    hero.soigner(20)
    print(hero)
    print(monstre)
    print(hero>monstre)
    print(hero.est_vivant())