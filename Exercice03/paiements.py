
from abc import ABC, abstractmethod


# Classe abstraite
class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant

    @abstractmethod
    def payer(self):
        pass


# Paiement par carte bancaire
class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not numero.isdigit() or len(numero) != 16:
            raise ValueError("Le numéro de carte doit contenir 16 chiffres.")
        if not cvv.isdigit() or len(cvv) != 3:
            raise ValueError("Le CVV doit contenir 3 chiffres.")

        self.numero = numero
        self.cvv = cvv

    def payer(self):
        return f"Paiement de {self._montant} DH effectué par Carte Bancaire."


# Paiement par PayPal
class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self.email = email
        self.token = token

    def payer(self):
        return f"Paiement de {self._montant} DH effectué par PayPal."


# Paiement par Crypto
class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self):
        return f"Paiement de {self._montant} DH effectué en Crypto ({self.reseau})."


# Fonction utilitaire
def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


# Programme principal
if __name__ == "__main__":

    paiements = [
        CarteBancaire(200, "1234567812345678", "123"),
        CarteBancaire(150, "9876543210987654", "456"),

        PayPal(300, "user1@gmail.com", "TOKEN123"),
        PayPal(100, "user2@gmail.com", "TOKEN456"),

        Crypto(500, "WALLET001", "BTC"),
        Crypto(250, "WALLET002", "ETH")
    ]

    traiter_paiements(paiements)
