# Track: RPG Character Manager
# Build every part in this one file.

# Character
# TODO: Character(character_id, name, health=100, energy=50) stores all four values
# TODO: Also store max_energy, which starts equal to energy
# TODO: heal(amount) adds to health
# TODO: take_damage(amount) takes from health
# TODO: rest() sets energy back to max_energy
# TODO: rename(new_name) raises ValueError for a blank name, then saves the stripped name
# TODO: __str__ returns "C001 Aria (100 HP)"


class Character:
    def __init__(self, character_id, name, health=100, energy=50):
        self.character_id = character_id
        self.name = name
        self.health = health
        self.energy = energy

    def max_energy(self, energy):
        self.energy = energy

    def heal(self, amount):
        self.health += amount

    def take_damage(self, amount):
        self.energy -= amount

    def rest(self, health):
        self.health = health

    def calculate_fee(self):
        raise NotImplementedError

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")


        self.name = new_name.strip()

    def __str__(self):
        return f"{self.character_id} {self.name} ({self.health}"


aria = Character(character_id= "C001", name="Aria" )  # TODO: Character("C001", "Aria")
bram = Character("C002", "Bram", health=70)  # TODO: Character("C002", "Bram", health=70)

aria.take_damage(30)
aria.heal(10)
bram.rename("Bram the Wise")

print(aria)
print(bram)
