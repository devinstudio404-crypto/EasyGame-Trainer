# EasyGame Trainer

A powerful, modular game trainer framework for memory manipulation and cheat management. Create custom trainers for your favorite games with an easy-to-use Python API.

## Features

- 🎮 **Modular Architecture**: Create custom trainers for any game
- 🔧 **Memory Manipulation**: Read and write game memory with ease
- 🎯 **Multiple Cheat Types**: Integer, Float, and Freeze cheats
- 💻 **Cross-Platform**: Works on Windows (with pymem) and includes mock support for other platforms
- 🖥️ **CLI Interface**: User-friendly command-line interface with colored output
- 📦 **Easy to Extend**: Simple API for creating custom cheats and trainers

## Installation

### From Source

```bash
git clone https://github.com/devinstudio404-crypto/EasyGame-Trainer.git
cd EasyGame-Trainer
pip install -r requirements.txt
pip install -e .
```

### Dependencies

- Python 3.7+
- pymem (Windows only)
- psutil
- colorama

## Quick Start

### Creating a Trainer

```python
from easygame_trainer import Trainer
from easygame_trainer.cheat import IntegerCheat, FloatCheat, FreezeCheat

# Create a trainer for your game
trainer = Trainer(
    game_name="My Game",
    process_name="mygame.exe"
)

# Add cheats
health_cheat = FreezeCheat(
    name="Infinite Health",
    description="Keeps health at maximum",
    memory=trainer.memory,
    address=0x12345678,
    freeze_value=999
)
trainer.add_cheat(health_cheat)

# Attach to the game process
trainer.attach()

# Enable cheats
trainer.enable_cheat("Infinite Health")
```

### Using the CLI

```bash
# Run with the example trainer
easygame-trainer easygame_trainer.trainers.example

# Run with your custom trainer
easygame-trainer path.to.your.trainer
```

## Creating Custom Trainers

### Step 1: Find Memory Addresses

Use tools like [Cheat Engine](https://www.cheatengine.org/) to find memory addresses for the values you want to modify.

### Step 2: Create Your Trainer Module

```python
# mytrainer.py
from easygame_trainer import Trainer
from easygame_trainer.cheat import IntegerCheat, FloatCheat, FreezeCheat

def create_trainer():
    trainer = Trainer(
        game_name="My Awesome Game",
        process_name="game.exe"
    )
    
    # Add infinite health
    trainer.add_cheat(FreezeCheat(
        name="Infinite Health",
        description="Keeps health at 100",
        memory=trainer.memory,
        address=0xDEADBEEF,
        freeze_value=100
    ))
    
    # Add unlimited money
    trainer.add_cheat(IntegerCheat(
        name="Max Money",
        description="Sets money to 999999",
        memory=trainer.memory,
        address=0xCAFEBABE,
        value=999999
    ))
    
    return trainer
```

### Step 3: Run Your Trainer

```bash
easygame-trainer mytrainer
```

## Cheat Types

### IntegerCheat

For whole number values (health, ammo, money, etc.)

```python
IntegerCheat(
    name="Infinite Ammo",
    description="Sets ammo to 9999",
    memory=trainer.memory,
    address=0x12345678,
    value=9999
)
```

### FloatCheat

For decimal values (speed, damage multiplier, etc.)

```python
FloatCheat(
    name="Speed Hack",
    description="Doubles movement speed",
    memory=trainer.memory,
    address=0x12345678,
    value=2.0
)
```

### FreezeCheat

Continuously writes a value to prevent it from changing

```python
FreezeCheat(
    name="Infinite Health",
    description="Keeps health frozen at max",
    memory=trainer.memory,
    address=0x12345678,
    freeze_value=999
)
```

## API Reference

### Trainer Class

- `attach()`: Attach to the game process
- `detach()`: Detach from the game process
- `add_cheat(cheat)`: Add a cheat to the trainer
- `remove_cheat(name)`: Remove a cheat
- `enable_cheat(name)`: Enable a specific cheat
- `disable_cheat(name)`: Disable a specific cheat
- `toggle_cheat(name)`: Toggle a cheat on/off
- `enable_all()`: Enable all cheats
- `disable_all()`: Disable all cheats
- `list_cheats()`: Get list of all cheats
- `is_process_running()`: Check if target process is running

### Memory Class

- `attach()`: Attach to a process
- `read_int(address)`: Read an integer from memory
- `write_int(address, value)`: Write an integer to memory
- `read_float(address)`: Read a float from memory
- `write_float(address, value)`: Write a float to memory
- `read_bytes(address, size)`: Read bytes from memory
- `write_bytes(address, data)`: Write bytes to memory
- `pattern_scan(pattern)`: Scan memory for a pattern

### Cheat Class

- `enable()`: Enable the cheat
- `disable()`: Disable the cheat
- `toggle()`: Toggle the cheat on/off
- `read_value()`: Read current value from memory
- `write_value(value)`: Write value to memory

## Examples

Check out the `easygame_trainer/trainers/example.py` file for a complete example trainer with various cheat types.

## Platform Support

- **Windows**: Full support with memory manipulation via pymem
- **Linux/macOS**: Limited support with mock operations (for development/testing)

## Safety and Legal Notice

⚠️ **Important**: This tool is for educational purposes only. 

- Only use trainers on single-player games
- Do not use on multiplayer or online games (you may get banned)
- Respect game developers and only use for personal enjoyment
- Memory manipulation may violate game Terms of Service

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

MIT License - See LICENSE file for details

## Support

For issues, questions, or contributions, please visit:
https://github.com/devinstudio404-crypto/EasyGame-Trainer

## Acknowledgments

- Built with [pymem](https://github.com/srounet/Pymem) for Windows memory manipulation
- Inspired by classic game trainers and cheat tools
