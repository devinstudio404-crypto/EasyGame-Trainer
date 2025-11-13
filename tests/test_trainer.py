"""
Unit tests for EasyGame Trainer
"""
import unittest
import sys
from unittest.mock import Mock, patch

from easygame_trainer import Trainer, Cheat
from easygame_trainer.cheat import IntegerCheat, FloatCheat, FreezeCheat
from easygame_trainer.memory import Memory, MemoryError
from easygame_trainer.trainer import TrainerError


class TestMemory(unittest.TestCase):
    """Test Memory class"""
    
    def test_memory_creation(self):
        """Test creating a Memory instance"""
        memory = Memory("test.exe")
        self.assertEqual(memory.process_name, "test.exe")
        self.assertIsNone(memory.process)
        self.assertIsNone(memory.base_address)
    
    def test_memory_attach_non_windows(self):
        """Test attaching on non-Windows platforms"""
        if sys.platform != "win32":
            memory = Memory("test.exe")
            result = memory.attach()
            self.assertTrue(result)


class TestCheat(unittest.TestCase):
    """Test Cheat classes"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.memory = Memory("test.exe")
        if sys.platform != "win32":
            self.memory.attach()
    
    def test_integer_cheat_creation(self):
        """Test creating an IntegerCheat"""
        cheat = IntegerCheat(
            name="Test Cheat",
            description="Test Description",
            memory=self.memory,
            address=0x12345678,
            value=999
        )
        self.assertEqual(cheat.name, "Test Cheat")
        self.assertEqual(cheat.description, "Test Description")
        self.assertEqual(cheat.address, 0x12345678)
        self.assertEqual(cheat.value, 999)
        self.assertFalse(cheat.enabled)
    
    def test_float_cheat_creation(self):
        """Test creating a FloatCheat"""
        cheat = FloatCheat(
            name="Speed",
            description="Speed multiplier",
            memory=self.memory,
            address=0x12345678,
            value=2.5
        )
        self.assertEqual(cheat.name, "Speed")
        self.assertEqual(cheat.value, 2.5)
    
    def test_freeze_cheat_creation(self):
        """Test creating a FreezeCheat"""
        cheat = FreezeCheat(
            name="Infinite Health",
            description="Freeze health at 100",
            memory=self.memory,
            address=0x12345678,
            freeze_value=100
        )
        self.assertEqual(cheat.name, "Infinite Health")
        self.assertEqual(cheat.freeze_value, 100)
    
    def test_cheat_string_representation(self):
        """Test cheat string representation"""
        cheat = IntegerCheat(
            name="Money",
            description="Max money",
            memory=self.memory,
            address=0x12345678,
            value=999999
        )
        str_repr = str(cheat)
        self.assertIn("Money", str_repr)
        self.assertIn("OFF", str_repr)
        self.assertIn("Max money", str_repr)


class TestTrainer(unittest.TestCase):
    """Test Trainer class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.trainer = Trainer(
            game_name="Test Game",
            process_name="test.exe"
        )
    
    def test_trainer_creation(self):
        """Test creating a Trainer"""
        self.assertEqual(self.trainer.game_name, "Test Game")
        self.assertEqual(self.trainer.process_name, "test.exe")
        self.assertFalse(self.trainer.attached)
        self.assertFalse(self.trainer.running)
        self.assertEqual(len(self.trainer.cheats), 0)
    
    def test_add_cheat(self):
        """Test adding a cheat to trainer"""
        cheat = IntegerCheat(
            name="Test",
            description="Test cheat",
            memory=self.trainer.memory,
            address=0x12345678,
            value=100
        )
        self.trainer.add_cheat(cheat)
        self.assertEqual(len(self.trainer.cheats), 1)
        self.assertIn("Test", self.trainer.cheats)
    
    def test_get_cheat(self):
        """Test getting a cheat by name"""
        cheat = IntegerCheat(
            name="Health",
            description="Health cheat",
            memory=self.trainer.memory,
            address=0x12345678,
            value=100
        )
        self.trainer.add_cheat(cheat)
        retrieved = self.trainer.get_cheat("Health")
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.name, "Health")
    
    def test_remove_cheat(self):
        """Test removing a cheat"""
        cheat = IntegerCheat(
            name="ToRemove",
            description="Test cheat",
            memory=self.trainer.memory,
            address=0x12345678,
            value=100
        )
        self.trainer.add_cheat(cheat)
        self.assertEqual(len(self.trainer.cheats), 1)
        
        result = self.trainer.remove_cheat("ToRemove")
        self.assertTrue(result)
        self.assertEqual(len(self.trainer.cheats), 0)
    
    def test_list_cheats(self):
        """Test listing all cheats"""
        cheat1 = IntegerCheat(
            name="Cheat1",
            description="First cheat",
            memory=self.trainer.memory,
            address=0x12345678,
            value=100
        )
        cheat2 = IntegerCheat(
            name="Cheat2",
            description="Second cheat",
            memory=self.trainer.memory,
            address=0x12345680,
            value=200
        )
        self.trainer.add_cheat(cheat1)
        self.trainer.add_cheat(cheat2)
        
        cheats = self.trainer.list_cheats()
        self.assertEqual(len(cheats), 2)
    
    def test_is_process_running(self):
        """Test checking if process is running"""
        # This will return False for our fake process
        result = self.trainer.is_process_running()
        self.assertFalse(result)
    
    @patch('psutil.process_iter')
    def test_is_process_running_mock(self, mock_process_iter):
        """Test process detection with mocked psutil"""
        mock_proc = Mock()
        mock_proc.info = {'name': 'test.exe'}
        mock_process_iter.return_value = [mock_proc]
        
        result = self.trainer.is_process_running()
        self.assertTrue(result)


class TestIntegration(unittest.TestCase):
    """Integration tests"""
    
    def test_create_example_trainer(self):
        """Test creating the example trainer"""
        from easygame_trainer.trainers.example import create_trainer
        
        trainer = create_trainer()
        self.assertIsNotNone(trainer)
        self.assertEqual(trainer.game_name, "Example Game")
        
        # Check that cheats were added
        cheats = trainer.list_cheats()
        self.assertGreater(len(cheats), 0)
        
        # Check specific cheats
        health_cheat = trainer.get_cheat("Infinite Health")
        self.assertIsNotNone(health_cheat)
        self.assertEqual(health_cheat.freeze_value, 999)


if __name__ == "__main__":
    unittest.main()
