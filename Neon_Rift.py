class Character:
    def __init__(self, name, health, coins, level):
        self.name = name
        self.__health = health
        self.coins = coins
        self.level = level

    # Getter for health
    @property
    def health(self):
        return self.__health

    # Setter for health
    @health.setter
    def health(self, value):
        if 0 <= value <= 100:
            self.__health = value
        else:
            raise ValueError("Health must be between 0 and 100!")

    # Display character information
    def display_info(self):
        print("\n===== CHARACTER INFO =====")
        print("Name:", self.name)
        print("Health:", self.health)
        print("Coins:", self.coins)
        print("Level:", self.level)

    # Basic attack
    def attack(self):
        print(self.name, "performed a basic attack!")

    # Take damage
    def take_damage(self, damage):
        if damage <= 0:
            print("Invalid damage!")
            return

        self.health = max(0, self.health - damage)
        print(self.name, "received", damage, "damage!")

        if self.health == 0:
            print(self.name, "has been defeated!")

    # Heal character
    def heal(self, amount):
        if amount <= 0:
            print("Invalid healing amount!")
            return

        old_health = self.health
        self.health = min(100, self.health + amount)

        print(self.name, "restored",
              self.health - old_health, "health!")

    # Display character
    def __str__(self):
        return f"{self.name} | HP: {self.health} | Coins: {self.coins}"


# SCOUT CLASS
class Scout(Character):
    def __init__(self, name="Scout", health=100, coins=0, level=1):
        super().__init__(name, health, coins, level)

    def attack(self):
        print("Scout performs a QUICK STRIKE!")

    def special_ability(self):
        print("Scout uses DOUBLE JUMP!")


# EMBER CLASS
class Ember(Character):
    def __init__(self, name="Ember", health=100, coins=0, level=1):
        super().__init__(name, health, coins, level)

    def attack(self):
        print("Ember attacks with FIRE!")

    def special_ability(self):
        print("Ember uses FIRE BLAST!")


# RIDGE CLASS
class Ridge(Character):
    def __init__(self, name="Ridge", health=100, coins=0, level=1):
        super().__init__(name, health, coins, level)

    def attack(self):
        print("Ridge performs a POWERFUL PUNCH!")

    def special_ability(self):
        print("Ridge activates SHIELD!")


# NOVA CLASS
class Nova(Character):
    def __init__(self, name="Nova", health=100, coins=0, level=1):
        super().__init__(name, health, coins, level)

    def attack(self):
        print("Nova attacks with ENERGY!")

    def special_ability(self):
        print("Nova uses ENERGY BLAST!")


# MAIN PROGRAM
def main():

    print("================================")
    print("         NEON RIFT")
    print("================================")

    print("\nChoose your character:")
    print("1. Scout")
    print("2. Ember")
    print("3. Ridge")
    print("4. Nova")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            player = Scout()
        elif choice == 2:
            player = Ember()
        elif choice == 3:
            player = Ridge()
        elif choice == 4:
            player = Nova()
        else:
            print("Invalid character selection!")
            return

        print("\nWelcome to NEON RIFT!")
        player.display_info()

        while player.health > 0:

            print("\n========== GAME MENU ==========")
            print("1. Display Character Info")
            print("2. Attack")
            print("3. Special Ability")
            print("4. Take Damage")
            print("5. Heal")
            print("6. Collect Coin")
            print("7. Exit")

            try:
                action = int(input("\nChoose an action: "))

                if action == 1:
                    player.display_info()

                elif action == 2:
                    player.attack()

                elif action == 3:
                    player.special_ability()

                elif action == 4:
                    damage = int(input("Enter damage: "))
                    player.take_damage(damage)

                elif action == 5:
                    amount = int(input("Enter healing amount: "))
                    player.heal(amount)

                elif action == 6:
                    player.coins += 1
                    print("You collected 1 coin!")
                    print("Total coins:", player.coins)

                elif action == 7:
                    print("Thanks for playing NEON RIFT!")
                    break

                else:
                    print("Invalid choice! Try again.")

            except ValueError:
                print("Please enter a valid number!")

    except ValueError:
        print("Invalid input! Please enter a number.")


if __name__ == "__main__":
    main()
