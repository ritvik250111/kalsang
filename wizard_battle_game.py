import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health

    def attack(self, opponent):
        damage = random.randint(
            max(1, self.attack_power - 5),
            self.attack_power + 5
        )

        opponent.health -= damage

        if opponent.health < 0:
            opponent.health = 0

        print(f"\n{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def heal(self):
        heal_amount = 20

        self.health += heal_amount

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"\n{self.name} heals for {heal_amount} health!")
        print(f"Current Health: {self.health}/{self.max_health}")

    def display_stats(self):
        print("\n----- STATS -----")
        print(f"Name: {self.name}")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Attack Power: {self.attack_power}")
        print("-----------------")


# Warrior class
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def power_strike(self, opponent):
        damage = self.attack_power + 15
        opponent.health -= damage

        if opponent.health < 0:
            opponent.health = 0

        print(f"\n{self.name} uses Power Strike!")
        print(f"Deals {damage} damage!")

    def battle_cry(self):
        self.attack_power += 5
        print(f"\n{self.name} uses Battle Cry!")
        print("Attack Power increased by 5!")


# Mage class
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def fireball(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage

        if opponent.health < 0:
            opponent.health = 0

        print(f"\n{self.name} casts Fireball!")
        print(f"Deals {damage} damage!")

    def mana_heal(self):
        heal_amount = 15

        self.health += heal_amount

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"\n{self.name} uses Mana Heal!")
        print(f"Restores {heal_amount} health!")


# Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)
        self.evade_next = False

    def quick_shot(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage

        if opponent.health < 0:
            opponent.health = 0

        print(f"\n{self.name} uses Quick Shot!")
        print(f"Deals {damage} damage!")

    def evade(self):
        self.evade_next = True
        print(f"\n{self.name} prepares to evade the next attack!")


# Paladin class
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=20)
        self.shield_active = False

    def holy_strike(self, opponent):
        damage = self.attack_power + 20
        opponent.health -= damage

        if opponent.health < 0:
            opponent.health = 0

        print(f"\n{self.name} uses Holy Strike!")
        print(f"Deals {damage} damage!")

    def divine_shield(self):
        self.shield_active = True
        print(f"\n{self.name} activates Divine Shield!")
        print("The next attack will be blocked.")


# Evil Wizard class
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"\n{self.name} regenerates 5 health!")
        print(f"Current Health: {self.health}/{self.max_health}")

    def attack(self, opponent):

        if hasattr(opponent, "evade_next") and opponent.evade_next:
            print(f"\n{opponent.name} evades the attack!")
            opponent.evade_next = False
            return

        if hasattr(opponent, "shield_active") and opponent.shield_active:
            print(f"\n{opponent.name}'s Divine Shield blocks the attack!")
            opponent.shield_active = False
            return

        super().attack(opponent)


def create_character():
    print("\nCHARACTER CREATION ")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Choose your class (1-4): ")
    name = input("Enter your character name: ")

    if class_choice == "1":
        return Warrior(name)

    elif class_choice == "2":
        return Mage(name)

    elif class_choice == "3":
        return Archer(name)

    elif class_choice == "4":
        return Paladin(name)

    else:
        print("Invalid choice. Warrior selected by default.")
        return Warrior(name)


def use_special_ability(player, wizard):

    if isinstance(player, Warrior):

        print("\n1. Power Strike")
        print("2. Battle Cry")

        choice = input("Choose ability: ")

        if choice == "1":
            player.power_strike(wizard)
        elif choice == "2":
            player.battle_cry()

    elif isinstance(player, Mage):

        print("\n1. Fireball")
        print("2. Mana Heal")

        choice = input("Choose ability: ")

        if choice == "1":
            player.fireball(wizard)
        elif choice == "2":
            player.mana_heal()

    elif isinstance(player, Archer):

        print("\n1. Quick Shot")
        print("2. Evade")

        choice = input("Choose ability: ")

        if choice == "1":
            player.quick_shot(wizard)
        elif choice == "2":
            player.evade()

    elif isinstance(player, Paladin):

        print("\n1. Holy Strike")
        print("2. Divine Shield")

        choice = input("Choose ability: ")

        if choice == "1":
            player.holy_strike(wizard)
        elif choice == "2":
            player.divine_shield()


def battle(player, wizard):

    print("\n===== BATTLE BEGINS =====")

    while player.health > 0 and wizard.health > 0:

        print(f"{player.name}: {player.health}/{player.max_health} HP")
        print(f"{wizard.name}: {wizard.health}/{wizard.max_health} HP")
    

        print("\nYour Turn")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == "1":
            player.attack(wizard)

        elif choice == "2":
            use_special_ability(player, wizard)

        elif choice == "3":
            player.heal()

        elif choice == "4":
            player.display_stats()
            continue

        else:
            print("Invalid choice!")
            continue

        if wizard.health <= 0:
            break

        print("\n===== WIZARD'S TURN =====")

        wizard.regenerate()

        if wizard.health > 0:
            wizard.attack(player)

        if player.health <= 0:
            break

    if wizard.health <= 0:
        print("\n===================================")
        print(" VICTORY!")
        print(f"{player.name} has defeated {wizard.name}!")
        print("The kingdom is saved!")
        print("===================================")

    else:
        print("\n===================================")
        print(" DEFEAT!")
        print(f"{wizard.name} has defeated {player.name}!")
        print("Darkness spreads across the land!")
        print("===================================")


def main():
    print("===================================")
    print("      WIZARD BATTLE GAME")
    print("===================================")

    player = create_character()
    wizard = EvilWizard("The Dark Wizard")

    battle(player, wizard)


if __name__ == "__main__":
    main()