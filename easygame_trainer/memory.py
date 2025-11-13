"""
Memory manipulation utilities for game trainers
"""
import sys
from typing import Optional, Any

# Platform-specific imports
if sys.platform == "win32":
    try:
        import pymem
        from pymem import pattern
        PYMEM_AVAILABLE = True
    except ImportError:
        PYMEM_AVAILABLE = False
else:
    PYMEM_AVAILABLE = False


class MemoryError(Exception):
    """Custom exception for memory operations"""
    pass


class Memory:
    """
    Cross-platform memory manipulation class
    """
    
    def __init__(self, process_name: str):
        """
        Initialize memory handler for a process
        
        Args:
            process_name: Name of the process to attach to
        """
        self.process_name = process_name
        self.process = None
        self.base_address = None
        
        if not PYMEM_AVAILABLE and sys.platform == "win32":
            raise MemoryError("pymem is required for Windows. Install it with: pip install pymem")
        
        if sys.platform != "win32":
            print("Warning: Memory manipulation is only fully supported on Windows")
    
    def attach(self) -> bool:
        """
        Attach to the target process
        
        Returns:
            bool: True if attachment was successful
        """
        if sys.platform != "win32":
            print(f"Mock: Would attach to process '{self.process_name}'")
            return True
            
        if not PYMEM_AVAILABLE:
            raise MemoryError("pymem not available")
        
        try:
            self.process = pymem.Pymem(self.process_name)
            self.base_address = self.process.base_address
            return True
        except Exception as e:
            raise MemoryError(f"Failed to attach to process: {e}")
    
    def read_int(self, address: int) -> Optional[int]:
        """
        Read an integer from memory
        
        Args:
            address: Memory address to read from
            
        Returns:
            int or None: The value read, or None if failed
        """
        if sys.platform != "win32":
            return 0
            
        if not self.process:
            raise MemoryError("Not attached to any process")
        
        try:
            return self.process.read_int(address)
        except Exception as e:
            print(f"Failed to read memory at {hex(address)}: {e}")
            return None
    
    def write_int(self, address: int, value: int) -> bool:
        """
        Write an integer to memory
        
        Args:
            address: Memory address to write to
            value: Value to write
            
        Returns:
            bool: True if write was successful
        """
        if sys.platform != "win32":
            print(f"Mock: Would write {value} to address {hex(address)}")
            return True
            
        if not self.process:
            raise MemoryError("Not attached to any process")
        
        try:
            self.process.write_int(address, value)
            return True
        except Exception as e:
            print(f"Failed to write memory at {hex(address)}: {e}")
            return False
    
    def read_float(self, address: int) -> Optional[float]:
        """
        Read a float from memory
        
        Args:
            address: Memory address to read from
            
        Returns:
            float or None: The value read, or None if failed
        """
        if sys.platform != "win32":
            return 0.0
            
        if not self.process:
            raise MemoryError("Not attached to any process")
        
        try:
            return self.process.read_float(address)
        except Exception as e:
            print(f"Failed to read memory at {hex(address)}: {e}")
            return None
    
    def write_float(self, address: int, value: float) -> bool:
        """
        Write a float to memory
        
        Args:
            address: Memory address to write to
            value: Value to write
            
        Returns:
            bool: True if write was successful
        """
        if sys.platform != "win32":
            print(f"Mock: Would write {value} to address {hex(address)}")
            return True
            
        if not self.process:
            raise MemoryError("Not attached to any process")
        
        try:
            self.process.write_float(address, value)
            return True
        except Exception as e:
            print(f"Failed to write memory at {hex(address)}: {e}")
            return False
    
    def read_bytes(self, address: int, size: int) -> Optional[bytes]:
        """
        Read bytes from memory
        
        Args:
            address: Memory address to read from
            size: Number of bytes to read
            
        Returns:
            bytes or None: The bytes read, or None if failed
        """
        if sys.platform != "win32":
            return b'\x00' * size
            
        if not self.process:
            raise MemoryError("Not attached to any process")
        
        try:
            return self.process.read_bytes(address, size)
        except Exception as e:
            print(f"Failed to read memory at {hex(address)}: {e}")
            return None
    
    def write_bytes(self, address: int, data: bytes) -> bool:
        """
        Write bytes to memory
        
        Args:
            address: Memory address to write to
            data: Bytes to write
            
        Returns:
            bool: True if write was successful
        """
        if sys.platform != "win32":
            print(f"Mock: Would write {len(data)} bytes to address {hex(address)}")
            return True
            
        if not self.process:
            raise MemoryError("Not attached to any process")
        
        try:
            self.process.write_bytes(address, data, len(data))
            return True
        except Exception as e:
            print(f"Failed to write memory at {hex(address)}: {e}")
            return False
    
    def pattern_scan(self, pattern_str: str) -> Optional[int]:
        """
        Scan memory for a pattern
        
        Args:
            pattern_str: Pattern to search for (e.g., "48 8B 05 ? ? ? ?")
            
        Returns:
            int or None: Address where pattern was found, or None
        """
        if sys.platform != "win32":
            return None
            
        if not self.process or not PYMEM_AVAILABLE:
            raise MemoryError("Not attached to any process")
        
        try:
            module = self.process.process_base
            address = pattern.pattern_scan_module(self.process.process_handle, module, pattern_str)
            return address
        except Exception as e:
            print(f"Pattern scan failed: {e}")
            return None
    
    def close(self):
        """Close the process handle"""
        if self.process:
            try:
                self.process.close_process()
            except:
                pass
            self.process = None
