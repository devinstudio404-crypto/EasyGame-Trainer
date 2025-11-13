"""
Main trainer class for managing cheats
"""
import time
import psutil
from typing import List, Optional, Dict
from .memory import Memory, MemoryError
from .cheat import Cheat


class TrainerError(Exception):
    """Custom exception for trainer operations"""
    pass


class Trainer:
    """
    Main trainer class that manages cheats for a game
    """
    
    def __init__(self, game_name: str, process_name: str):
        """
        Initialize a trainer for a game
        
        Args:
            game_name: Display name of the game
            process_name: Process name to attach to (e.g., "game.exe")
        """
        self.game_name = game_name
        self.process_name = process_name
        self.memory = Memory(process_name)
        self.cheats: Dict[str, Cheat] = {}
        self.attached = False
        self.running = False
    
    def add_cheat(self, cheat: Cheat) -> None:
        """
        Add a cheat to the trainer
        
        Args:
            cheat: Cheat instance to add
        """
        self.cheats[cheat.name] = cheat
    
    def remove_cheat(self, name: str) -> bool:
        """
        Remove a cheat from the trainer
        
        Args:
            name: Name of the cheat to remove
            
        Returns:
            bool: True if removed successfully
        """
        if name in self.cheats:
            cheat = self.cheats[name]
            if cheat.enabled:
                cheat.disable()
            del self.cheats[name]
            return True
        return False
    
    def get_cheat(self, name: str) -> Optional[Cheat]:
        """
        Get a cheat by name
        
        Args:
            name: Name of the cheat
            
        Returns:
            Cheat or None: The cheat if found
        """
        return self.cheats.get(name)
    
    def list_cheats(self) -> List[Cheat]:
        """
        Get list of all cheats
        
        Returns:
            List of all cheats
        """
        return list(self.cheats.values())
    
    def is_process_running(self) -> bool:
        """
        Check if the target process is running
        
        Returns:
            bool: True if process is running
        """
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'] == self.process_name:
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        return False
    
    def attach(self) -> bool:
        """
        Attach to the game process
        
        Returns:
            bool: True if attachment was successful
        """
        if self.attached:
            return True
        
        if not self.is_process_running():
            raise TrainerError(f"Process '{self.process_name}' is not running")
        
        try:
            success = self.memory.attach()
            if success:
                self.attached = True
                print(f"Successfully attached to {self.process_name}")
            return success
        except MemoryError as e:
            raise TrainerError(f"Failed to attach: {e}")
    
    def detach(self) -> None:
        """Detach from the game process"""
        if self.attached:
            # Disable all active cheats
            for cheat in self.cheats.values():
                if cheat.enabled:
                    cheat.disable()
            
            self.memory.close()
            self.attached = False
            print(f"Detached from {self.process_name}")
    
    def enable_cheat(self, name: str) -> bool:
        """
        Enable a cheat by name
        
        Args:
            name: Name of the cheat to enable
            
        Returns:
            bool: True if successful
        """
        if not self.attached:
            raise TrainerError("Not attached to process")
        
        cheat = self.get_cheat(name)
        if not cheat:
            raise TrainerError(f"Cheat '{name}' not found")
        
        return cheat.enable()
    
    def disable_cheat(self, name: str) -> bool:
        """
        Disable a cheat by name
        
        Args:
            name: Name of the cheat to disable
            
        Returns:
            bool: True if successful
        """
        cheat = self.get_cheat(name)
        if not cheat:
            raise TrainerError(f"Cheat '{name}' not found")
        
        return cheat.disable()
    
    def toggle_cheat(self, name: str) -> bool:
        """
        Toggle a cheat by name
        
        Args:
            name: Name of the cheat to toggle
            
        Returns:
            bool: New state (True = enabled)
        """
        if not self.attached:
            raise TrainerError("Not attached to process")
        
        cheat = self.get_cheat(name)
        if not cheat:
            raise TrainerError(f"Cheat '{name}' not found")
        
        return cheat.toggle()
    
    def enable_all(self) -> None:
        """Enable all cheats"""
        if not self.attached:
            raise TrainerError("Not attached to process")
        
        for cheat in self.cheats.values():
            cheat.enable()
    
    def disable_all(self) -> None:
        """Disable all cheats"""
        for cheat in self.cheats.values():
            if cheat.enabled:
                cheat.disable()
    
    def update(self) -> None:
        """
        Update all active cheats (for freeze cheats)
        Call this in a loop for continuous operation
        """
        if not self.attached:
            return
        
        for cheat in self.cheats.values():
            if cheat.enabled and hasattr(cheat, 'update'):
                cheat.update()
    
    def start(self, update_interval: float = 0.1) -> None:
        """
        Start the trainer main loop
        
        Args:
            update_interval: Time between updates in seconds
        """
        if not self.attached:
            raise TrainerError("Not attached to process")
        
        self.running = True
        print(f"Trainer started for {self.game_name}")
        print("Press Ctrl+C to stop")
        
        try:
            while self.running:
                self.update()
                time.sleep(update_interval)
        except KeyboardInterrupt:
            print("\nStopping trainer...")
            self.stop()
    
    def stop(self) -> None:
        """Stop the trainer main loop"""
        self.running = False
        self.disable_all()
        self.detach()
        print("Trainer stopped")
    
    def __enter__(self):
        """Context manager entry"""
        self.attach()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.stop()
