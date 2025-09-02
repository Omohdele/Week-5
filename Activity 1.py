# Class: Character
class Character:
    def __init__(self, name, universe):
        self.name = name
        self.universe = universe

    def info(self):
        return f"{self.name} from {self.universe}"


# Class: Superhero (inherits from Character)
class Superhero(Character):
    def __init__(self, name, universe, power, weapon):
        super().__init__(name, universe)  # call parent constructor
        self.power = power
        self.weapon = weapon
        self.is_in_action = False

    # Method: activate hero
    def activate(self):
        if not self.is_in_action:
            self.is_in_action = True
            return f"{self.name} is now in action, ready to fight!"
        return f"{self.name} is already fighting!"

    # Method: attack
    def attack(self, enemy):
        if self.is_in_action:
            return f"{self.name} attacks {enemy} with {self.weapon} using {self.power}!"
        return f"{self.name} must activate before attacking."

    # Method: retreat
    def retreat(self):
        if self.is_in_action:
            self.is_in_action = False
            return f"{self.name} has retreated to recover."
        return f"{self.name} is already resting."

    # Override (Polymorphism): info
    def info(self):
        return f"{self.name} | Universe: {self.universe} | Power: {self.power} | Weapon: {self.weapon}"


# Usage with Spiderman & Superman
spiderman = Superhero("Spiderman", "Marvel", "Spider-sense & agility", "Web-shooters")
superman = Superhero("Superman", "DC", "Super strength & flight", "Heat vision")

print(spiderman.info())
print(spiderman.activate())
print(spiderman.attack("Green Goblin"))
print(spiderman.retreat())

print("\n" + superman.info())
print(superman.activate())
print(superman.attack("Lex Luthor"))
