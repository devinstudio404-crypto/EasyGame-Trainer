"""
Example game trainer demonstrating how to create a custom trainer

This is a template/example showing how to create trainers for specific games.
To create a trainer for your game:

1. Find the game's process name (e.g., using Task Manager)
2. Use a memory scanner like Cheat Engine to find memory addresses
3. Create cheats using the appropriate cheat classes
4. Add them to your trainer

Note: This example uses placeholder addresses and won't work with a real game.
"""

from easygame_trainer import Trainer
from easygame_trainer.cheat import IntegerCheat, FloatCheat, FreezeCheat


def create_trainer():
    """
    Create and configure the trainer
    
    Returns:
        Trainer: Configured trainer instance
    """
    # Create trainer for the example game
    # Replace "game.exe" with the actual process name of your game
    trainer = Trainer(
        game_name="Example Game",
        process_name="game.exe"
    )
    
    # Example 1: Infinite Health
    # This freezes the health value at 999
    health_cheat = FreezeCheat(
        name="Infinite Health",
        description="Sets health to 999 and keeps it frozen",
        memory=trainer.memory,
        address=0x12345678,  # Replace with actual address
        freeze_value=999
    )
    trainer.add_cheat(health_cheat)
    
    # Example 2: Infinite Ammo
    # This sets ammo to a high value
    ammo_cheat = IntegerCheat(
        name="Infinite Ammo",
        description="Sets ammunition to 9999",
        memory=trainer.memory,
        address=0x12345680,  # Replace with actual address
        value=9999
    )
    trainer.add_cheat(ammo_cheat)
    
    # Example 3: Speed Hack
    # This modifies the player's movement speed
    speed_cheat = FloatCheat(
        name="Speed Boost",
        description="Increases player movement speed to 2x",
        memory=trainer.memory,
        address=0x12345690,  # Replace with actual address
        value=2.0
    )
    trainer.add_cheat(speed_cheat)
    
    # Example 4: Infinite Money
    money_cheat = IntegerCheat(
        name="Infinite Money",
        description="Sets money/gold to 999999",
        memory=trainer.memory,
        address=0x123456A0,  # Replace with actual address
        value=999999
    )
    trainer.add_cheat(money_cheat)
    
    # Example 5: God Mode
    # This freezes the god mode flag to enabled
    godmode_cheat = IntegerCheat(
        name="God Mode",
        description="Enables invincibility",
        memory=trainer.memory,
        address=0x123456B0,  # Replace with actual address
        value=1
    )
    trainer.add_cheat(godmode_cheat)
    
    return trainer


# For direct script execution
if __name__ == "__main__":
    from easygame_trainer.cli import CLI
    
    trainer = create_trainer()
    cli = CLI(trainer)
    cli.run()
