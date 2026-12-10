class Book : 
    def __init__(self, isbn, title, priceET):
        self.isbn = isbn
        self.title = title
        self.priceET = priceET

    def __str__(self):
        return f"{self.isbn} {self.title} {self.priceET} euros"

    def get_price_it(self, taxe):
        return self.priceET * (1+taxe)

if __name__ == "__main__":
    l1=Book("1234","Musso",3.99)
    l2=Book("5678","Fable",5.75)
    l3=Book("9101","Roman",2.50)
    for livre in [l1, l2, l3]:
        print(f"{livre.isbn} {livre.title} {livre.get_price_it(0.055):.2f} euros ")