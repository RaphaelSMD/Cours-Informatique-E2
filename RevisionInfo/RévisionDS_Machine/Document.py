from pymongo import MongoClient

class Document :
    def __init__(self,titre,auteur):
        self.titre = titre
        self.auteur = auteur

    def afficher_infos(self):
        return f"Titre : {self.titre} - Auteur : {self.auteur}"

    def to_dict(self):
        return { 
            "titre" : self.titre,
            "auteur" : self.auteur
        }

class LivreAudio(Document):
    def __init__(self, titre, auteur, duree):
        super().__init__(titre, auteur)
        self.duree=duree 

    def afficher_infos(self):
        return f"{super().afficher_infos()} - Durée : {self.duree} min"

    def to_dict(self):
        return { 
            "titre" : self.titre,
            "auteur" : self.auteur,
            "duree" : self.duree,
            "type" : "audio"
                }

client = MongoClient("mongodb://localhost:27017/")
db = client["bibliotheque"]
collection = db["documents"]
doc1=Document("1984","George Orwell")
audio1=LivreAudio("Le Petit Prince", "Antoine de Saint-Exupéry", 120)
print(doc1.afficher_infos())
print(audio1.afficher_infos())
collection.insert_one(doc1.to_dict())
collection.insert_one(audio1.to_dict())

for doc in collection.find():
    print(doc)

livre_trouve = collection.find_one({"titre": "1984"})
print(livre_trouve)

collection.update_one( 
    {"titre" : "Le Petit Prince"},
    {"$set": {"duree": 150}}
)
collection.delete_one({"titre": "1984"})

for doc in collection.find():
    print(doc)
