import random

class Character:
    def __init__ (self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack_power = attack_power
        self.potions = 3

    def attack(self, target):
        print(f"\n{self.name} attacks {target.name}!")
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)

        if random.random() < 0.2:
            damage *= 2
            print("Critical Hit")
        target.take_damage(damage)

    def take_damage(self, amount):
        self.hp -= amount
        self.hp = max(self.hp, 0)
        print(f"{self.name} took {amount} damage! HP: {self.hp}/{self.max_hp}")
    
    def is_alive(self):
        return self.hp > 0
    
    def heal(self):
        if self.potions > 0:
            self.potions -= 1
            heal_amount = 15
            self.hp += heal_amount
            self.hp = min(self.hp, self.max_hp)
            print(f"\n{self.name} healed for {heal_amount}! HP: {self.hp}/{self.max_hp}")
            print(f"Potions left: {self.potions}")
        else:
            print("No Potions")

    def level_up(self):
        self.max_hp += 20
        self.hp = self.max_hp
        self.attack_power += 5
        self.potions += 1
        print(f"\nLeveled Up, HP: {self.max_hp}, Attack: {self.attack_power}")
            
        
user_name = input("Hero's name?: ")
hero = Character(user_name, 100, 20) 
enemies_defeated = 0

while hero.is_alive():
    villain_hp = 50 + (enemies_defeated * 10)
    villain = Character("Goblin", villain_hp, 12 + enemies_defeated)

    print(f"\n--- A {villain.name} appears (Level {enemies_defeated + 1})! ---")

    while hero.is_alive() and  villain.is_alive():
        print(f"\n--- {hero.name}: {hero.hp}HP | {villain.name}: {villain.hp}HP ---")
        choice = input("Do you want to (1) Attack or (2) Heal?: ")

        if choice == "1":
            hero.attack(villain)
        elif choice == "2":
            if hero.potions > 0:
                hero.heal()
            else:
                print("No Potions")
                continue
        else:
            print("Invalid choice, you lost your turn.")

        if not villain.is_alive():
            print(f"{villain.name} has been defeated")
            enemies_defeated += 1
            hero.level_up()
            break

        villain.attack(hero)

        if not hero.is_alive():
            print(f"{hero.name} has died, Game Over, you defeated {enemies_defeated} enemies.")
            break

        input("\nPress Enter for the next round...")
