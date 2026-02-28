# RPG Battle System

A polished, feature-rich turn-based RPG battle system written in Python with modular architecture and multiple game mechanics.

## 🎮 Features

### Core Features
- **Turn-based Combat**: Strategic attack and defend system
- **Multiple Enemy Types**: Goblins, Orcs, Trolls, and Dragons with unique stats
- **Leveling System**: Gain XP and level up to improve stats
- **Gold & Currency**: Earn gold from battles to potentially buy items
- **Health Potions**: Use potions to heal during battle
- **Status Effects**: Poison and stun effects for tactical gameplay

### Advanced Mechanics
- **Defense System**: Block incoming damage or dodge attacks
- **Special Skills**: Power Strike, Defend, and Poison Attack
- **AI Enemy Logic**: Enemies strategically defend when low health
- **Visual Feedback**: Health bars and status indicators
- **Difficulty Modes**: Easy, Normal, and Hard difficulty settings
- **Battle Statistics**: Track battles won, total XP, and final stats

## 📁 Project Structure

```
RPG_Battle_System/
├── main.py              # Entry point - Run this to start the game
├── game.py              # Game logic, battle system, and main loop
├── character.py         # Character class with all battle mechanics
├── config.py            # Configuration constants and game settings
├── utils.py             # Utility functions for UI and formatting
└── README.md            # This file
```

## 🚀 How to Run

### Windows
```powershell
python main.py
```

### Linux/Mac
```bash
python3 main.py
```

## 🎮 Gameplay

1. **Start Game**
   - Enter your hero's name
   - Select difficulty (Easy, Normal, Hard)

2. **Battle System**
   - Choose from 6 actions each turn:
     1. **Attack**: Normal attack with variance and critical chance
     2. **Heal**: Use a potion to restore health
     3. **Power Strike**: Increased damage attack (1.8x multiplier)
     4. **Poison Attack**: Deal damage and poison the enemy
     5. **Defend**: Boost defense for next turn
     6. **View Stats**: Check your character stats

3. **Progression**
   - Defeat enemies to gain XP and gold
   - Level up to increase HP, Attack, Defense, and Potions
   - Fight increasingly stronger enemies

4. **Victory/Defeat**
   - Win: Enemy defeated, you gain rewards
   - Lose: Your hero falls, game ends with final statistics

## 📊 Combat Mechanics

### Attack System
- Base damage + random variance (-5 to +5)
- 20% critical hit chance (2x damage)
- Enemy defense reduces incoming damage
- 10% dodge chance completely avoids damage
- 15% block chance reduces damage by 50%

### Status Effects
- **Poison**: Deals 3 damage per turn
- **Stun**: Prevents attacking for one turn

### Leveling
- Gain XP from defeating enemies
- XP requirement increases with each level
- Level up bonuses:
  - +20 Max HP
  - +5 Attack Power
  - +2 Defense
  - +1 Potion

## 🎯 Enemy Types

| Enemy | HP Multiplier | Attack Multiplier | Strategy |
|-------|---------------|-------------------|----------|
| Goblin | 1.0x | 1.0x | Baseline |
| Orc | 1.3x | 1.2x | Stronger |
| Troll | 1.5x | 0.9x | Tanky |
| Dragon | 2.0x | 1.5x | Dangerous |

## ⚙️ Configuration

All game constants are stored in `config.py` and can be customized:

- **Combat**: Critical chance, attack variance, damage multipliers
- **Progression**: XP requirements, potion healing, stat gains
- **Difficulty**: Enemy stat multipliers for each difficulty
- **Game Balance**: All numerical values for tweaking

## 🛠️ Code Quality

- **Modular Design**: Separate files for different concerns
- **Clear Documentation**: Docstrings for all classes and methods
- **Error Handling**: Try-catch blocks for graceful error recovery
- **Input Validation**: Menu validation and error messages
- **Clean Architecture**: Single Responsibility Principle followed

## 🔮 Potential Enhancements

- Inventory system with multiple item types
- Boss battles with unique mechanics
- Save/Load game state
- Leaderboard system
- Multiple character classes
- Skill trees for specialization
- Procedural enemy generation
- Multiplayer or turn-based network play

## 📝 License

Free to use and modify for educational purposes.

---

**Enjoy your adventure!** ⚔️
