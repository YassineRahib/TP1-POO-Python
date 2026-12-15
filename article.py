class Article:
    def __init__(self, reference: str, designation: str,
                 prix_ht: float, stock: int):
        if prix_ht < 0 or stock < 0:
            raise ValueError("Prix ou stock invalide.")

        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self):
        return self.prix_ht * self.stock
    def ajouter_stock(self, quantite):
        if quantite < 0:
            raise ValueError("Quantité négative interdite.")

        self.stock += quantite

    def __str__(self):
        return f"[{self.reference}] {self.designation} - Stock: {self.stock} - Prix HT: {self.prix_ht:.2f}€"


a1 = Article("REF-001", "Clavier Mécanique", 89.99, 10)

print(a1.valeur_stock())

a1.ajouter_stock(5)

print(a1)