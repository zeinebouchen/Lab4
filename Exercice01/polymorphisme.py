
class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


# Extension 1 : Ajouter la classe Vache
class Vache(Animal):
    def parler(self):
        return "Meuh !"


# Extension 2 : Fonction pour faire parler un animal
def faire_parler(animal):
    print(animal.parler())


# Extension 3 : Duck typing avec la classe Robot
class Robot:
    def parler(self):
        return "Bonjour !"


# Exemple d'utilisation
animaux = [Chien(), Chat(), Chien(), Vache(), Robot()]

for a in animaux:
    faire_parler(a)
