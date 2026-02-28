"""Character class for the RPG Battle System."""

import random
from config import *


class Character:
    """Base character class for heroes and enemies."""

    def __init__(self, name, hp, attack_power, defense=0, char_type="Hero"):
        """Initialize a character.
        
        Args:
            name: Character name
            hp: Health points
            attack_power: Attack damage
            defense: Defense value (reduces damage taken)
            char_type: Character type (Hero or Enemy)
        """
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.char_type = char_type
        self.status_effects = []  # List of status effects (poison, stun, etc.)
        self.level = 1
        
        # Hero-specific attributes
        if char_type == "Hero":
            self.potions = INITIAL_POTIONS
            self.gold = 0
            self.xp = 0
            self.xp_to_level = XP_TO_LEVEL_UP
            self.inventory = []
            self.battles_won = 0
            
    def attack(self, target):
        """Attack a target.
        
        Args:
            target: Target character
            
        Returns:
            dict: Attack result with damage and details
        """
        if self.is_stunned():
            print(f"\n{self.name} is stunned and cannot attack!")
            return {"damage": 0, "critical": False, "status": "stunned"}

        print(f"\n{self.name} attacks {target.name}!")
        
        # Calculate base damage with variance
        damage = random.randint(
            self.attack_power - ATTACK_VARIANCE,
            self.attack_power + ATTACK_VARIANCE
        )
        
        is_critical = False
        if random.random() < CRITICAL_HIT_CHANCE:
            damage *= CRITICAL_HIT_MULTIPLIER
            is_critical = True
            print("⚡ CRITICAL HIT!")
        
        # Target defense reduces damage
        damage = max(1, damage - target.defense // 2)
        
        # Apply dodge
        if random.random() < DODGE_CHANCE:
            print(f"🔄 {target.name} dodged the attack!")
            damage = 0
        
        target.take_damage(damage)
        return {"damage": damage, "critical": is_critical}

    def take_damage(self, amount):
        """Take damage with defense and block consideration.
        
        Args:
            amount: Damage amount
        """
        if amount == 0:
            return
            
        # Check if block
        if random.random() < BLOCK_CHANCE:
            amount = int(amount * (1 - BLOCK_DAMAGE_REDUCTION))
            print(f"🛡️ {self.name} blocked part of the damage!")
        
        self.hp -= amount
        self.hp = max(self.hp, 0)
        
        # Display current status
        status_bar = self._create_health_bar()
        print(f"{self.name} took {amount} damage! {status_bar} {self.hp}/{self.max_hp}")
        
        # Check for poison damage
        if "poison" in self.status_effects:
            poison_damage = 3
            self.hp = max(0, self.hp - poison_damage)
            print(f"☠️ Poison deals {poison_damage} additional damage!")

    def _create_health_bar(self, length=20):
        """Create a visual health bar."""
        percentage = self.hp / self.max_hp
        filled = int(percentage * length)
        bar = "█" * filled + "░" * (length - filled)
        return f"[{bar}]"

    def is_alive(self):
        """Check if character is alive."""
        return self.hp > 0

    def heal(self):
        """Use a potion to heal."""
        if self.char_type != "Hero":
            print("Only heroes can use potions!")
            return False

        if self.potions > 0:
            self.potions -= 1
            heal_amount = POTION_HEAL_AMOUNT
            self.hp += heal_amount
            self.hp = min(self.hp, self.max_hp)
            print(f"\n💊 {self.name} healed for {heal_amount}! HP: {self.hp}/{self.max_hp}")
            print(f"Potions left: {self.potions}")
            return True
        else:
            print("❌ No potions left!")
            return False

    def use_skill(self, target, skill_name):
        """Use a special skill.
        
        Args:
            target: Target character
            skill_name: Name of the skill
            
        Returns:
            bool: Whether skill was used successfully
        """
        skills = {
            "power_strike": {"damage_mult": 1.8, "cost": 0},
            "defend": {"defense_boost": 10, "cost": 0},
            "poison_attack": {"damage_mult": 1.3, "poison": True, "cost": 0},
        }
        
        if skill_name not in skills:
            return False

        skill = skills[skill_name]
        print(f"\n⚔️ {self.name} uses {skill_name}!")
        
        if skill_name == "power_strike":
            damage = int(self.attack_power * skill["damage_mult"])
            target.take_damage(damage)
            
        elif skill_name == "defend":
            self.defense += skill["defense_boost"]
            print(f"🛡️ Defense increased to {self.defense} for one turn!")
            
        elif skill_name == "poison_attack":
            damage = int(self.attack_power * skill["damage_mult"])
            target.take_damage(damage)
            if "poison" not in target.status_effects:
                target.status_effects.append("poison")
                print(f"☠️ {target.name} is now poisoned!")
        
        return True

    def level_up(self):
        """Increase character level and stats."""
        self.level += 1
        self.max_hp += LEVEL_UP_HP_GAIN
        self.hp = self.max_hp
        self.attack_power += LEVEL_UP_ATTACK_GAIN
        self.defense += 2
        
        if self.char_type == "Hero":
            self.potions += LEVEL_UP_POTION_GAIN
            self.xp = 0
            self.xp_to_level = int(XP_TO_LEVEL_UP * 1.1 ** (self.level - 1))
            
            print(f"\n🎉 LEVEL UP! You are now level {self.level}!")
            print(f"   ❤️  Max HP: {self.max_hp}")
            print(f"   ⚔️  Attack: {self.attack_power}")
            print(f"   🛡️  Defense: {self.defense}")

    def gain_xp(self, amount):
        """Gain experience points.
        
        Args:
            amount: XP amount
            
        Returns:
            int: Number of levels gained
        """
        if self.char_type != "Hero":
            return 0

        self.xp += amount
        levels_gained = 0
        
        while self.xp >= self.xp_to_level:
            self.level_up()
            levels_gained += 1
        
        return levels_gained

    def gain_gold(self, amount):
        """Gain gold currency.
        
        Args:
            amount: Gold amount
        """
        if self.char_type != "Hero":
            return
        
        self.gold += amount
        print(f"💰 Gained {amount} gold!")

    def is_stunned(self):
        """Check if character is stunned."""
        return "stun" in self.status_effects

    def reset_status_effects(self):
        """Reset status effects for new turn."""
        if "stun" in self.status_effects:
            self.status_effects.remove("stun")
