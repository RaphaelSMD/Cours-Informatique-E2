class Triangle :
    def __init__(self, base=1, hauteur=1):
        self.base=base
        self.hauteur=hauteur
        self.nom="triangle" 

    def aire(self):
        return (self.base*self.hauteur)/2

    def __str__(self):
        return f"Le {self.nom} a comme dimensions : {self.base} base et {self.hauteur} hauteur et comme aire : {self.aire()}"

class TriangleEquilateral(Triangle):
    def __init__(self, cote=1):
        super().__init__(cote,cote)
        self.nom="triangle équilatéral"

if __name__ == "__main__":
    t1=Triangle(3,4)
    t2=TriangleEquilateral(5)
    print(t1)
    print(t2)
