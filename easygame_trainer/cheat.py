"""
Cheat base class for game trainers
"""
from typing import Optional, Any
from .memory import Memory


class Cheat:
    """
    Base class for all cheats
    """
    
    def __init__(self, name: str, description: str, memory: Memory, address: int):
        """
        Initialize a cheat
        
        Args:
            name: Name of the cheat
            description: Description of what the cheat does
            memory: Memory handler instance
            address: Memory address to manipulate
        """
        self.name = name
        self.description = description
        self.memory = memory
        self.address = address
        self.enabled = False
        self.original_value = None
    
    def enable(self) -> bool:
        """
        Enable the cheat
        
        Returns:
            bool: True if successful
        """
        if self.enabled:
            return True
        
        # Store original value before modifying
        self.original_value = self.read_value()
        success = self.apply()
        if success:
            self.enabled = True
        return success
    
    def disable(self) -> bool:
        """
        Disable the cheat and restore original value
        
        Returns:
            bool: True if successful
        """
        if not self.enabled:
            return True
        
        success = self.restore()
        if success:
            self.enabled = False
        return success
    
    def toggle(self) -> bool:
        """
        Toggle the cheat on/off
        
        Returns:
            bool: New state (True = enabled)
        """
        if self.enabled:
            self.disable()
        else:
            self.enable()
        return self.enabled
    
    def read_value(self) -> Optional[Any]:
        """
        Read the current value from memory
        Override in subclasses for specific data types
        
        Returns:
            The current value or None if failed
        """
        return self.memory.read_int(self.address)
    
    def write_value(self, value: Any) -> bool:
        """
        Write a value to memory
        Override in subclasses for specific data types
        
        Args:
            value: Value to write
            
        Returns:
            bool: True if successful
        """
        return self.memory.write_int(self.address, value)
    
    def apply(self) -> bool:
        """
        Apply the cheat effect
        Override in subclasses to implement specific cheat behavior
        
        Returns:
            bool: True if successful
        """
        raise NotImplementedError("Subclasses must implement apply()")
    
    def restore(self) -> bool:
        """
        Restore original value
        
        Returns:
            bool: True if successful
        """
        if self.original_value is not None:
            return self.write_value(self.original_value)
        return True
    
    def __str__(self) -> str:
        status = "ON" if self.enabled else "OFF"
        return f"{self.name} [{status}]: {self.description}"


class IntegerCheat(Cheat):
    """Cheat for integer values"""
    
    def __init__(self, name: str, description: str, memory: Memory, address: int, value: int):
        super().__init__(name, description, memory, address)
        self.value = value
    
    def apply(self) -> bool:
        return self.write_value(self.value)


class FloatCheat(Cheat):
    """Cheat for float values"""
    
    def __init__(self, name: str, description: str, memory: Memory, address: int, value: float):
        super().__init__(name, description, memory, address)
        self.value = value
    
    def read_value(self) -> Optional[float]:
        return self.memory.read_float(self.address)
    
    def write_value(self, value: float) -> bool:
        return self.memory.write_float(self.address, value)
    
    def apply(self) -> bool:
        return self.write_value(self.value)


class FreezeCheat(Cheat):
    """Cheat that freezes a value"""
    
    def __init__(self, name: str, description: str, memory: Memory, address: int, freeze_value: Any):
        super().__init__(name, description, memory, address)
        self.freeze_value = freeze_value
    
    def apply(self) -> bool:
        return self.write_value(self.freeze_value)
    
    def update(self) -> bool:
        """
        Update the frozen value (call this in a loop)
        
        Returns:
            bool: True if successful
        """
        if self.enabled:
            return self.write_value(self.freeze_value)
        return True
