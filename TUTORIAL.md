# EasyGame Trainer - Tutorial

This tutorial will guide you through creating your first game trainer using EasyGame Trainer.

## Prerequisites

- Python 3.7 or higher
- Windows OS (for actual memory manipulation)
- A game you want to create a trainer for
- [Cheat Engine](https://www.cheatengine.org/) (for finding memory addresses)

## Step 1: Installation

First, install EasyGame Trainer:

```bash
git clone https://github.com/devinstudio404-crypto/EasyGame-Trainer.git
cd EasyGame-Trainer
pip install -r requirements.txt
pip install -e .
```

## Step 2: Finding Memory Addresses

Before creating a trainer, you need to find the memory addresses of the values you want to modify.

### Using Cheat Engine

1. **Open Cheat Engine** and attach it to your game process
2. **Search for a value** (e.g., your current health: 100)
3. **Change the value in-game** (e.g., take damage, now health is 75)
4. **Search again** with the new value
5. **Repeat** until you have 1-5 addresses
6. **Test the addresses** by modifying them in Cheat Engine
7. **Note down the working address**

### Finding the Base Address

For a more stable trainer, you'll want to find the base address:

1. In Cheat Engine, right-click the address
2. Select "Pointer scan for this address"
3. Find a pointer path that works across game restarts
4. Use the base address + offsets in your trainer

## Step 3: Creating Your First Trainer

Create a new Python file for your trainer (e.g., `my_game_trainer.py`):

```python
from easygame_trainer import Trainer
from easygame_trainer.cheat import IntegerCheat, FloatCheat, FreezeCheat

def create_trainer():
    """
    Create a trainer for My Game
    """
    # Replace with your game's actual process name
    # Find this in Task Manager (e.g., "game.exe")
    trainer = Trainer(
        game_name="My Awesome Game",
        process_name="mygame.exe"
    )
    
    # Add your cheats here
    # Example: Infinite Health
    trainer.add_cheat(FreezeCheat(
        name="Infinite Health",
        description="Keeps health frozen at 100",
        memory=trainer.memory,
        address=0x12345678,  # Replace with your found address
        freeze_value=100     # Replace with desired value
    ))
    
    return trainer

# Allow running directly
if __name__ == "__main__":
    from easygame_trainer.cli import CLI
    trainer = create_trainer()
    cli = CLI(trainer)
    cli.run()
```

## Step 4: Running Your Trainer

### Method 1: Direct Execution

```bash
python my_game_trainer.py
```

### Method 2: Using the CLI

```bash
easygame-trainer my_game_trainer
```

## Step 5: Adding More Cheats

### Integer Cheat Example (Money, Ammo, etc.)

```python
trainer.add_cheat(IntegerCheat(
    name="Infinite Money",
    description="Sets money to 999999",
    memory=trainer.memory,
    address=0xDEADBEEF,  # Your address here
    value=999999
))
```

### Float Cheat Example (Speed, Damage Multiplier, etc.)

```python
trainer.add_cheat(FloatCheat(
    name="Speed Hack",
    description="Increases speed by 2x",
    memory=trainer.memory,
    address=0xCAFEBABE,  # Your address here
    value=2.0
))
```

### Freeze Cheat Example (Health, Energy, etc.)

```python
trainer.add_cheat(FreezeCheat(
    name="Infinite Stamina",
    description="Keeps stamina at maximum",
    memory=trainer.memory,
    address=0xFEEDFACE,  # Your address here
    freeze_value=100
))
```

## Step 6: Using Your Trainer

1. **Start your game** first
2. **Run the trainer**
3. The trainer will attach to the game process
4. Use the menu to:
   - List all available cheats
   - Enable/disable individual cheats
   - Toggle cheats on/off
   - Enable/disable all cheats at once

## Advanced: Creating Custom Cheat Types

You can create your own cheat types by extending the `Cheat` class:

```python
from easygame_trainer.cheat import Cheat

class CustomCheat(Cheat):
    def __init__(self, name, description, memory, address, custom_param):
        super().__init__(name, description, memory, address)
        self.custom_param = custom_param
    
    def apply(self):
        """Implement your custom cheat logic"""
        # Your code here
        return self.write_value(self.custom_param)
    
    def restore(self):
        """Restore original value"""
        if self.original_value is not None:
            return self.write_value(self.original_value)
        return True
```

## Tips and Best Practices

### Finding Stable Addresses

- Use pointer scans in Cheat Engine for addresses that work across restarts
- Test your addresses after restarting the game
- Use base address + offset calculations for stability

### Testing Your Trainer

1. Test each cheat individually
2. Check that enabling/disabling works correctly
3. Verify that cheats don't conflict with each other
4. Test after game restarts

### Debugging

If your trainer doesn't work:

1. **Process name wrong?** Check Task Manager
2. **Address changed?** Addresses may change between game versions
3. **Access denied?** Run as administrator
4. **Data type wrong?** Try different cheat types (int vs float)
5. **Pointer changed?** Re-do the pointer scan

### Safety Considerations

- **Save your game** before using trainers
- Test in a **safe environment** (not online/multiplayer)
- Some games have **anti-cheat** systems
- Use at your own risk

## Example: Complete Trainer

Here's a complete example for a hypothetical game:

```python
from easygame_trainer import Trainer
from easygame_trainer.cheat import IntegerCheat, FloatCheat, FreezeCheat

def create_trainer():
    trainer = Trainer(
        game_name="Space Adventure",
        process_name="SpaceGame.exe"
    )
    
    # Health
    trainer.add_cheat(FreezeCheat(
        name="Infinite Health",
        description="Keeps health at 100",
        memory=trainer.memory,
        address=0x00A1B2C3,
        freeze_value=100
    ))
    
    # Ammo
    trainer.add_cheat(IntegerCheat(
        name="Infinite Ammo",
        description="Sets ammo to 999",
        memory=trainer.memory,
        address=0x00A1B2D0,
        value=999
    ))
    
    # Money
    trainer.add_cheat(IntegerCheat(
        name="Max Credits",
        description="Sets credits to 9999999",
        memory=trainer.memory,
        address=0x00A1B2E0,
        value=9999999
    ))
    
    # Speed
    trainer.add_cheat(FloatCheat(
        name="Speed Boost",
        description="Increases movement speed",
        memory=trainer.memory,
        address=0x00A1B2F0,
        value=1.5
    ))
    
    return trainer

if __name__ == "__main__":
    from easygame_trainer.cli import CLI
    trainer = create_trainer()
    cli = CLI(trainer)
    cli.run()
```

## Troubleshooting

### "Process not found" error
- Make sure the game is running
- Check the process name in Task Manager
- Try running as administrator

### "Failed to attach" error
- Run the trainer as administrator
- Close other programs that might interfere
- Check if anti-cheat is blocking

### Cheats don't work
- Verify addresses with Cheat Engine
- Check if you're using the right data type
- Game version might have changed

## Next Steps

- Study the example trainer in `easygame_trainer/trainers/example.py`
- Read the API documentation in the README
- Experiment with different cheat types
- Share your trainers with the community

Happy training! 🎮
