"""Battle system and game logic."""

import random
from character import Character
from config import *
from utils import *


class Battle:
    """Handles battle mechanics and flow."""
    
    def __init__(self, hero, enemy):
        """Initialize a battle.
        
        Args:
            hero: Hero character
            enemy: Enemy character
        """
        self.hero = hero
        self.enemy = enemy
        self.round = 0
        self.battle_log = []
        
    def start(self):
        """Start the battle."""
        print_header(f"Battle Start: {self.hero.name} vs {self.enemy.name}")
        print(f"Enemy Level: {self.enemy.level}")
        
    def player_turn(self):
        """Handle player's turn."""
        while True:
            print_battle_status(self.hero, self.enemy)
            
            # Display available actions
            actions = [
                "Attack",
                "Heal",
                "Power Strike (High Damage)",
                "Poison Attack",
                "Defend (Boost Defense)",
                "View Stats"
            ]
            
            choice = get_menu_choice("What will you do?", actions)
            
            if choice == 1:
                self.hero.attack(self.enemy)
                return
            elif choice == 2:
                if self.hero.heal():
                    return
            elif choice == 3:
                self.hero.use_skill(self.enemy, "power_strike")
                return
            elif choice == 4:
                self.hero.use_skill(self.enemy, "poison_attack")
                return
            elif choice == 5:
                self.hero.use_skill(self.enemy, "defend")
                return
            elif choice == 6:
                print(format_stats(self.hero))
            
    def enemy_turn(self):
        """Handle enemy's turn."""
        # AI logic for enemy
        if self.enemy.hp < self.enemy.max_hp * 0.3:
            # Defend if low health
            self.enemy.use_skill(self.hero, "defend")
        else:
            # Use power strike occasionally
            if random.random() < 0.3:
                self.enemy.use_skill(self.hero, "power_strike")
            else:
                self.enemy.attack(self.hero)
    
    def run_round(self):
        """Execute one battle round."""
        self.round += 1
        print(f"\n{'─' * 50}")
        print(f"Round {self.round}")
        print(f"{'─' * 50}")
        
        # Reset defense boosts
        self.hero.defense = max(5, self.hero.defense - 5)
        
        self.player_turn()
        
        if not self.enemy.is_alive():
            return "hero_win"
        
        self.enemy_turn()
        
        if not self.hero.is_alive():
            return "hero_loss"
        
        input("\nPress Enter for the next round...")
        return None

    def end(self, result):
        """End the battle and display results.
        
        Args:
            result: "hero_win" or "hero_loss"
            
        Returns:
            dict: Battle rewards
        """
        rewards = {"xp": 0, "gold": 0}
        
        if result == "hero_win":
            print_header(f"Victory! {self.enemy.name} has been defeated!")
            
            # Calculate rewards
            base_xp = BASE_XP_REWARD + (XP_SCALE_PER_LEVEL * self.enemy.level)
            base_gold = GOLD_PER_LEVEL * self.enemy.level
            
            rewards["xp"] = int(base_xp)
            rewards["gold"] = int(base_gold)
            
            print(f"📊 Experience: +{rewards['xp']} XP")
            print(f"💰 Gold: +{rewards['gold']}")
            
            self.hero.gain_xp(rewards["xp"])
            self.hero.gain_gold(rewards["gold"])
            self.hero.battles_won += 1
            
        else:
            print_header(f"Defeat! {self.hero.name} has fallen...")
            print(f"You defeated {self.hero.battles_won} enemies before falling.")
        
        return rewards


class EnemyGenerator:
    """Generate enemies based on level and difficulty."""
    
    @staticmethod
    def create_enemy(level, difficulty_mult=1.0):
        """Create an enemy with stats based on level.
        
        Args:
            level: Enemy level
            difficulty_mult: Difficulty multiplier
            
        Returns:
            Character: Generated enemy
        """
        # Select random enemy type
        enemy_type = random.choice(list(ENEMY_TYPES.keys()))
        type_stats = ENEMY_TYPES[enemy_type]
        
        # Calculate stats
        base_hp = BASE_ENEMY_HP + (HP_SCALE_PER_LEVEL * (level - 1))
        base_attack = BASE_ENEMY_ATTACK + (ATTACK_SCALE_PER_LEVEL * (level - 1))
        
        hp = int(base_hp * type_stats["hp_mult"] * difficulty_mult)
        attack = int(base_attack * type_stats["atk_mult"] * difficulty_mult)
        defense = max(0, level)
        
        enemy = Character(
            name=enemy_type,
            hp=hp,
            attack_power=attack,
            defense=defense,
            char_type="Enemy"
        )
        enemy.level = level
        
        return enemy


class Game:
    """Main game class."""
    
    def __init__(self):
        """Initialize the game."""
        self.hero = None
        self.difficulty = "Normal"
        self.enemies_defeated = 0
        self.game_over = False
        self.difficulty_multiplier = 1.0
        
    def setup_game(self):
        """Setup game with player input."""
        print_header("RPG Battle System")
        
        # Get player name
        hero_name = input("What is your hero's name?: ").strip()
        if not hero_name:
            hero_name = "Hero"
        
        # Select difficulty
        difficulties = list(DIFFICULTIES.keys())
        print("\nSelect difficulty:")
        difficulty_choice = get_menu_choice("", difficulties)
        self.difficulty = difficulties[difficulty_choice - 1]
        self.difficulty_multiplier = DIFFICULTIES[self.difficulty]["enemy_atk_mult"]
        
        # Create hero
        self.hero = Character(
            name=hero_name,
            hp=INITIAL_HP,
            attack_power=INITIAL_ATTACK,
            defense=INITIAL_DEFENSE,
            char_type="Hero"
        )
        
        print_header(f"Welcome, {hero_name}!")
        print(f"Difficulty: {self.difficulty}")
    
    def main_loop(self):
        """Main game loop."""
        while self.hero.is_alive() and not self.game_over:
            try:
                # Generate enemy
                enemy_level = self.enemies_defeated + 1
                enemy = EnemyGenerator.create_enemy(
                    enemy_level,
                    self.difficulty_multiplier
                )
                
                # Start battle
                battle = Battle(self.hero, enemy)
                battle.start()
                
                # Battle loop
                while self.hero.is_alive() and enemy.is_alive():
                    result = battle.run_round()
                    if result:
                        break
                
                # Determine battle outcome
                if self.hero.is_alive() and not enemy.is_alive():
                    battle.end("hero_win")
                    self.enemies_defeated += 1
                else:
                    battle.end("hero_loss")
                    self.game_over = True
                
                if self.game_over:
                    break
                
                # Ask to continue
                if not get_yes_no_input("\nContinue to next battle? (y/n): "):
                    self.print_final_stats()
                    self.game_over = True
                    
            except KeyboardInterrupt:
                print("\n\nGame interrupted by player.")
                self.game_over = True
            except Exception as e:
                print(f"An error occurred: {e}")
                self.game_over = True
    
    def print_final_stats(self):
        """Print final game statistics."""
        print_header("Game Over")
        print(f"Final Stats for {self.hero.name}:")
        print(f"┌─────────────────────────────┐")
        print(f"│ Level: {self.hero.level:<21} │")
        print(f"│ Enemies Defeated: {self.enemies_defeated:<11} │")
        print(f"│ Total Gold: {self.hero.gold:<18} │")
        print(f"│ Total XP: {self.hero.xp:<20} │")
        print(f"│ Final HP: {self.hero.hp}/{self.hero.max_hp:<16} │")
        print(f"└─────────────────────────────┘")
    
    def run(self):
        """Run the entire game."""
        self.setup_game()
        self.main_loop()
        print("\nThanks for playing!")
