class CompteBancaire :
    taux_interet = 0.02

    def __init__ (self, titulaire, solde=0.0):
        self.titulaire = titulaire
        self.solde = solde

    def deposer(self,montant):
        if montant > 0 :
            self.solde += montant

    def retirer(self,montant):
        if self.solde >= montant :
            self.solde -= montant 
        else :
            print("Solde insuffisant")

    def calculer_interets(self):
        return self.solde * self.taux_interet 

    def __str__(self):
        return f"Le titulaire du compte bancaire est {self.titulaire} avec un solde de : {self.solde}"

    def __eq__(self, autre_compte):
        return self.solde == autre_compte.solde

if __name__ == "__main__":
    c1 = CompteBancaire("Alice", 100.0)
    c2 = CompteBancaire("Bob")
    c1.deposer(50.0)
    c1.retirer(200.0)
    c1.retirer(30.0)
    print(c1)
    print(c2)
    print(c1.calculer_interets())
    c2.deposer(120.0)
    print(c1==c2)

