class Article:
    def __init__(self, nom, prix, quantite=1):
        self.nom = nom
        self.prix = prix 
        self.quantite = quantite 

    def total(self) :
        return self.prix * self.quantite 

    def __str__(self):
        return f"{self.nom} (x{self.quantite}) : {self.total()}"

    def __add__(self, autre_article):
        return self.total() + autre_article.total()

    def __lt__(self, autre_article):
        return self.prix < autre_article.prix

class Panier:
    def __init__(self):
        self.articles = []

    def ajouter(self, article):
        self.articles.append(article)

    def prix_total(self):
        total = 0.0
        for article in self.articles:
            total+=article.total()
        return total 

    def __str__(self):
        texte = "Contenu du panier : \n"
        for article in self.articles:
            texte+= f"- {article}\n"
        texte+= f"Total à payer : {self.prix_total():.2f} euros"
        return texte

if __name__ == "__main__":
    a1=Article("Cahier",2.5,3)
    a2=Article("Stylo", 1.2)
    a3=Article("Gomme",0.8,2)

    print(a1+a1)
    print(a3<a1)
    mon_panier=Panier()
    mon_panier.ajouter(a1)
    mon_panier.ajouter(a2)
    mon_panier.ajouter(a3)
    print(mon_panier)