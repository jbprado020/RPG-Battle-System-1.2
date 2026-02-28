"""Game configuration and constants."""

# Player settings
INITIAL_HP = 100
INITIAL_ATTACK = 20
INITIAL_POTIONS = 3
INITIAL_DEFENSE = 0

# Healing settings
POTION_HEAL_AMOUNT = 15
LEVEL_UP_HP_GAIN = 20
LEVEL_UP_ATTACK_GAIN = 5
LEVEL_UP_POTION_GAIN = 1

# Battle settings
CRITICAL_HIT_CHANCE = 0.2
CRITICAL_HIT_MULTIPLIER = 2
ATTACK_VARIANCE = 5

# Enemy settings
BASE_ENEMY_HP = 50
BASE_ENEMY_ATTACK = 12
HP_SCALE_PER_LEVEL = 10
ATTACK_SCALE_PER_LEVEL = 1

# Loot settings
BASE_XP_REWARD = 50
XP_SCALE_PER_LEVEL = 25
GOLD_PER_LEVEL = 10

# Game mechanics
XP_TO_LEVEL_UP = 100
BLOCK_CHANCE = 0.15
BLOCK_DAMAGE_REDUCTION = 0.5
DODGE_CHANCE = 0.1
DODGE_DAMAGE_REDUCTION = 0.0  # Complete avoidance

# Enemy Types
ENEMY_TYPES = {
    "Goblin": {"hp_mult": 1.0, "atk_mult": 1.0},
    "Orc": {"hp_mult": 1.3, "atk_mult": 1.2},
    "Troll": {"hp_mult": 1.5, "atk_mult": 0.9},
    "Dragon": {"hp_mult": 2.0, "atk_mult": 1.5},
}

# Difficulty settings
DIFFICULTIES = {
    "Easy": {"enemy_hp_mult": 0.8, "enemy_atk_mult": 0.8, "reward_mult": 0.8},
    "Normal": {"enemy_hp_mult": 1.0, "enemy_atk_mult": 1.0, "reward_mult": 1.0},
    "Hard": {"enemy_hp_mult": 1.3, "enemy_atk_mult": 1.3, "reward_mult": 1.5},
}
