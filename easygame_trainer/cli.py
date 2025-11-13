"""
Command-line interface for EasyGame Trainer
"""
import sys
import os
from typing import Optional
from colorama import init, Fore, Style

from .trainer import Trainer, TrainerError
from .memory import MemoryError

# Initialize colorama for cross-platform colored output
init(autoreset=True)


class CLI:
    """Command-line interface for the trainer"""
    
    def __init__(self, trainer: Trainer):
        """
        Initialize CLI
        
        Args:
            trainer: Trainer instance to control
        """
        self.trainer = trainer
        self.running = False
    
    def print_header(self) -> None:
        """Print the application header"""
        print(f"{Fore.CYAN}{'=' * 60}")
        print(f"{Fore.CYAN}EasyGame Trainer v1.0.0")
        print(f"{Fore.CYAN}{'=' * 60}{Style.RESET_ALL}")
        print(f"Game: {Fore.GREEN}{self.trainer.game_name}{Style.RESET_ALL}")
        print(f"Process: {Fore.YELLOW}{self.trainer.process_name}{Style.RESET_ALL}")
        print()
    
    def print_menu(self) -> None:
        """Print the main menu"""
        print(f"\n{Fore.CYAN}Available Commands:{Style.RESET_ALL}")
        print("  1. List cheats")
        print("  2. Enable cheat")
        print("  3. Disable cheat")
        print("  4. Toggle cheat")
        print("  5. Enable all cheats")
        print("  6. Disable all cheats")
        print("  7. Show status")
        print("  0. Exit")
        print()
    
    def list_cheats(self) -> None:
        """Display all available cheats"""
        cheats = self.trainer.list_cheats()
        if not cheats:
            print(f"{Fore.YELLOW}No cheats available{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}Available Cheats:{Style.RESET_ALL}")
        print("-" * 60)
        for i, cheat in enumerate(cheats, 1):
            status_color = Fore.GREEN if cheat.enabled else Fore.RED
            status = "ON" if cheat.enabled else "OFF"
            print(f"{i}. {Fore.WHITE}{cheat.name}{Style.RESET_ALL}")
            print(f"   Status: {status_color}[{status}]{Style.RESET_ALL}")
            print(f"   {cheat.description}")
            print(f"   Address: {Fore.YELLOW}0x{cheat.address:X}{Style.RESET_ALL}")
            print()
    
    def show_status(self) -> None:
        """Show trainer status"""
        print(f"\n{Fore.CYAN}Trainer Status:{Style.RESET_ALL}")
        print("-" * 60)
        
        attached = "Yes" if self.trainer.attached else "No"
        attached_color = Fore.GREEN if self.trainer.attached else Fore.RED
        print(f"Attached: {attached_color}{attached}{Style.RESET_ALL}")
        
        running = self.trainer.is_process_running()
        running_color = Fore.GREEN if running else Fore.RED
        print(f"Process Running: {running_color}{running}{Style.RESET_ALL}")
        
        enabled_count = sum(1 for c in self.trainer.list_cheats() if c.enabled)
        total_count = len(self.trainer.list_cheats())
        print(f"Active Cheats: {Fore.YELLOW}{enabled_count}/{total_count}{Style.RESET_ALL}")
        print()
    
    def select_cheat(self) -> Optional[str]:
        """
        Let user select a cheat
        
        Returns:
            str or None: Name of selected cheat
        """
        cheats = self.trainer.list_cheats()
        if not cheats:
            print(f"{Fore.YELLOW}No cheats available{Style.RESET_ALL}")
            return None
        
        print(f"\n{Fore.CYAN}Select a cheat:{Style.RESET_ALL}")
        for i, cheat in enumerate(cheats, 1):
            status = "ON" if cheat.enabled else "OFF"
            print(f"  {i}. {cheat.name} [{status}]")
        
        try:
            choice = input(f"\nEnter number (1-{len(cheats)}): ").strip()
            idx = int(choice) - 1
            if 0 <= idx < len(cheats):
                return cheats[idx].name
            else:
                print(f"{Fore.RED}Invalid selection{Style.RESET_ALL}")
                return None
        except (ValueError, KeyboardInterrupt):
            return None
    
    def run(self) -> None:
        """Run the interactive CLI"""
        self.print_header()
        
        # Try to attach to process
        print(f"{Fore.YELLOW}Checking for game process...{Style.RESET_ALL}")
        if not self.trainer.is_process_running():
            print(f"{Fore.RED}Warning: Process '{self.trainer.process_name}' is not running{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Start the game and then run the trainer{Style.RESET_ALL}")
            return
        
        try:
            self.trainer.attach()
        except (TrainerError, MemoryError) as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
            return
        
        self.running = True
        
        while self.running:
            try:
                self.print_menu()
                choice = input(f"{Fore.CYAN}Enter command: {Style.RESET_ALL}").strip()
                
                if choice == "1":
                    self.list_cheats()
                
                elif choice == "2":
                    cheat_name = self.select_cheat()
                    if cheat_name:
                        try:
                            self.trainer.enable_cheat(cheat_name)
                            print(f"{Fore.GREEN}✓ Enabled: {cheat_name}{Style.RESET_ALL}")
                        except TrainerError as e:
                            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
                
                elif choice == "3":
                    cheat_name = self.select_cheat()
                    if cheat_name:
                        try:
                            self.trainer.disable_cheat(cheat_name)
                            print(f"{Fore.GREEN}✓ Disabled: {cheat_name}{Style.RESET_ALL}")
                        except TrainerError as e:
                            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
                
                elif choice == "4":
                    cheat_name = self.select_cheat()
                    if cheat_name:
                        try:
                            enabled = self.trainer.toggle_cheat(cheat_name)
                            status = "enabled" if enabled else "disabled"
                            print(f"{Fore.GREEN}✓ Toggled {cheat_name} [{status}]{Style.RESET_ALL}")
                        except TrainerError as e:
                            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
                
                elif choice == "5":
                    try:
                        self.trainer.enable_all()
                        print(f"{Fore.GREEN}✓ All cheats enabled{Style.RESET_ALL}")
                    except TrainerError as e:
                        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
                
                elif choice == "6":
                    self.trainer.disable_all()
                    print(f"{Fore.GREEN}✓ All cheats disabled{Style.RESET_ALL}")
                
                elif choice == "7":
                    self.show_status()
                
                elif choice == "0":
                    print(f"{Fore.YELLOW}Exiting...{Style.RESET_ALL}")
                    self.running = False
                
                else:
                    print(f"{Fore.RED}Invalid command{Style.RESET_ALL}")
            
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Interrupted by user{Style.RESET_ALL}")
                self.running = False
            
            except Exception as e:
                print(f"{Fore.RED}Unexpected error: {e}{Style.RESET_ALL}")
        
        # Cleanup
        self.trainer.stop()
        print(f"{Fore.GREEN}Goodbye!{Style.RESET_ALL}")


def main():
    """Main entry point for CLI"""
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Usage: easygame-trainer <trainer_module>{Style.RESET_ALL}")
        print(f"\nExample: easygame-trainer easygame_trainer.trainers.example")
        print(f"\nAvailable trainers:")
        
        # Try to list available trainers
        trainers_dir = os.path.join(os.path.dirname(__file__), "trainers")
        if os.path.exists(trainers_dir):
            for file in os.listdir(trainers_dir):
                if file.endswith(".py") and not file.startswith("__"):
                    trainer_name = file[:-3]
                    print(f"  - easygame_trainer.trainers.{trainer_name}")
        
        sys.exit(1)
    
    # Import the specified trainer module
    trainer_module = sys.argv[1]
    
    try:
        # Dynamic import
        import importlib
        module = importlib.import_module(trainer_module)
        
        # Get the trainer instance
        if hasattr(module, "create_trainer"):
            trainer = module.create_trainer()
        elif hasattr(module, "trainer"):
            trainer = module.trainer
        else:
            print(f"{Fore.RED}Error: Trainer module must define 'create_trainer()' function or 'trainer' variable{Style.RESET_ALL}")
            sys.exit(1)
        
        # Run the CLI
        cli = CLI(trainer)
        cli.run()
    
    except ImportError as e:
        print(f"{Fore.RED}Error: Could not import trainer module '{trainer_module}'{Style.RESET_ALL}")
        print(f"{Fore.RED}{e}{Style.RESET_ALL}")
        sys.exit(1)
    
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
        sys.exit(1)


if __name__ == "__main__":
    main()
