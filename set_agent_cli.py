#!/usr/bin/env python3
"""
Interactive CLI for the Set Operations Agent
"""

import sys
import os
from typing import List, Optional
import argparse
from set_agent import SetAgent, SetAgentNLI


class SetAgentCLI:
    """Command Line Interface for the Set Agent."""
    
    def __init__(self):
        self.agent = SetAgent()
        self.nli = SetAgentNLI()
        self.running = True
    
    def display_banner(self):
        """Display the welcome banner."""
        print("=" * 60)
        print("   🔢 AI SET OPERATIONS AGENT 🔢")
        print("   Specialized in Mathematical Set Operations")
        print("=" * 60)
        print()
        print("Available commands:")
        print("  help, h              - Show help")
        print("  create <name> <elements> - Create a new set")
        print("  list, ls             - List all sets")
        print("  show <name>          - Show a specific set")
        print("  union <sets...>      - Union of sets")
        print("  intersect <sets...>  - Intersection of sets")
        print("  diff <set1> <set2>   - Difference (set1 - set2)")
        print("  symdiff <set1> <set2> - Symmetric difference")
        print("  subset <set1> <set2> - Check if set1 ⊆ set2")
        print("  analyze <set1> <set2> - Analyze relationship")
        print("  cardinality <name>   - Get set size")
        print("  power <name>         - Power set")
        print("  cartesian <set1> <set2> - Cartesian product")
        print("  export [filename]    - Export sets to JSON")
        print("  import <filename>    - Import sets from JSON")
        print("  clear                - Clear all sets")
        print("  history              - Show operation history")
        print("  natural <command>    - Use natural language")
        print("  quit, exit, q        - Exit the program")
        print("=" * 60)
        print()
    
    def run(self):
        """Main CLI loop."""
        self.display_banner()
        
        while self.running:
            try:
                command = input("SetAgent> ").strip()
                if not command:
                    continue
                
                self.process_command(command)
                
            except KeyboardInterrupt:
                print("\n\nGoodbye! 👋")
                break
            except EOFError:
                break
    
    def process_command(self, command: str):
        """Process a single command."""
        parts = command.split()
        if not parts:
            return
        
        cmd = parts[0].lower()
        args = parts[1:]
        
        try:
            if cmd in ['quit', 'exit', 'q']:
                self.running = False
                print("Goodbye! 👋")
                
            elif cmd in ['help', 'h']:
                self.show_help()
                
            elif cmd == 'create':
                self.create_set_command(args)
                
            elif cmd in ['list', 'ls']:
                self.list_sets_command()
                
            elif cmd == 'show':
                self.show_set_command(args)
                
            elif cmd == 'union':
                self.union_command(args)
                
            elif cmd == 'intersect':
                self.intersection_command(args)
                
            elif cmd == 'diff':
                self.difference_command(args)
                
            elif cmd == 'symdiff':
                self.symmetric_difference_command(args)
                
            elif cmd == 'subset':
                self.subset_command(args)
                
            elif cmd == 'analyze':
                self.analyze_command(args)
                
            elif cmd == 'cardinality':
                self.cardinality_command(args)
                
            elif cmd == 'power':
                self.power_set_command(args)
                
            elif cmd == 'cartesian':
                self.cartesian_product_command(args)
                
            elif cmd == 'export':
                self.export_command(args)
                
            elif cmd == 'import':
                self.import_command(args)
                
            elif cmd == 'clear':
                self.clear_command()
                
            elif cmd == 'history':
                self.history_command()
                
            elif cmd == 'natural':
                self.natural_language_command(' '.join(args))
                
            else:
                print(f"❌ Unknown command: {cmd}")
                print("Type 'help' for available commands.")
                
        except Exception as e:
            print(f"❌ Error: {str(e)}")
    
    def show_help(self):
        """Show detailed help."""
        help_text = """
🔢 SET OPERATIONS AGENT HELP 🔢

BASIC COMMANDS:
  create <name> <elements>     Create a set with given elements
                               Example: create A 1,2,3,4,5
                               Example: create B {a,b,c,d}
  
  list                         List all stored sets
  show <name>                  Display a specific set
  clear                        Remove all stored sets

SET OPERATIONS:
  union <set1> <set2> ...      Union: A ∪ B ∪ C ...
  intersect <set1> <set2> ...  Intersection: A ∩ B ∩ C ...
  diff <set1> <set2>           Difference: A - B
  symdiff <set1> <set2>        Symmetric Difference: A ⊕ B
  cartesian <set1> <set2>      Cartesian Product: A × B

ANALYSIS:
  subset <set1> <set2>         Check if set1 ⊆ set2
  analyze <set1> <set2>        Comprehensive relationship analysis
  cardinality <name>           Get the size of a set
  power <name>                 Generate power set

ADVANCED:
  export [filename]            Export sets to JSON file
  import <filename>            Import sets from JSON file
  history                      Show operation history
  natural <command>            Use natural language
                               Example: natural create set X with elements 1,2,3

NATURAL LANGUAGE EXAMPLES:
  natural create set A with elements 1,2,3,4,5
  natural union of A and B
  natural is A subset of B
  natural analyze A and B

TYPE HANDLING:
  - Numbers: 1,2,3 or 1.5,2.7
  - Strings: hello,world or "hello world","test"
  - Mixed: 1,hello,2.5,"test string"
  - Set notation: {1,2,3} or 1,2,3
        """
        print(help_text)
    
    def create_set_command(self, args: List[str]):
        """Handle create set command."""
        if len(args) < 2:
            print("❌ Usage: create <name> <elements>")
            print("   Example: create A 1,2,3,4,5")
            return
        
        name = args[0]
        elements_str = ' '.join(args[1:])
        
        try:
            created_set = self.agent.create_set(name, elements_str)
            print(f"✅ Created set '{name}': {created_set}")
        except Exception as e:
            print(f"❌ Failed to create set: {str(e)}")
    
    def list_sets_command(self):
        """List all stored sets."""
        sets = self.agent.list_sets()
        if not sets:
            print("📭 No sets stored.")
            return
        
        print("📋 Stored sets:")
        for name, set_obj in sets.items():
            print(f"  {name}: {set_obj} (|{name}| = {len(set_obj)})")
    
    def show_set_command(self, args: List[str]):
        """Show a specific set."""
        if len(args) != 1:
            print("❌ Usage: show <name>")
            return
        
        name = args[0]
        try:
            set_obj = self.agent.get_set(name)
            print(f"📊 Set '{name}': {set_obj}")
            print(f"   Cardinality: |{name}| = {len(set_obj)}")
        except KeyError:
            print(f"❌ Set '{name}' not found.")
    
    def union_command(self, args: List[str]):
        """Handle union command."""
        if len(args) < 2:
            print("❌ Usage: union <set1> <set2> [set3 ...]")
            return
        
        try:
            result = self.agent.union(*args)
            print(f"🔗 Union of {', '.join(args)}: {result}")
            print(f"   Cardinality: |result| = {len(result)}")
        except Exception as e:
            print(f"❌ Error computing union: {str(e)}")
    
    def intersection_command(self, args: List[str]):
        """Handle intersection command."""
        if len(args) < 2:
            print("❌ Usage: intersect <set1> <set2> [set3 ...]")
            return
        
        try:
            result = self.agent.intersection(*args)
            print(f"∩ Intersection of {', '.join(args)}: {result}")
            print(f"   Cardinality: |result| = {len(result)}")
        except Exception as e:
            print(f"❌ Error computing intersection: {str(e)}")
    
    def difference_command(self, args: List[str]):
        """Handle difference command."""
        if len(args) != 2:
            print("❌ Usage: diff <set1> <set2>")
            return
        
        try:
            result = self.agent.difference(args[0], args[1])
            print(f"➖ {args[0]} - {args[1]}: {result}")
            print(f"   Cardinality: |result| = {len(result)}")
        except Exception as e:
            print(f"❌ Error computing difference: {str(e)}")
    
    def symmetric_difference_command(self, args: List[str]):
        """Handle symmetric difference command."""
        if len(args) != 2:
            print("❌ Usage: symdiff <set1> <set2>")
            return
        
        try:
            result = self.agent.symmetric_difference(args[0], args[1])
            print(f"⊕ {args[0]} ⊕ {args[1]}: {result}")
            print(f"   Cardinality: |result| = {len(result)}")
        except Exception as e:
            print(f"❌ Error computing symmetric difference: {str(e)}")
    
    def subset_command(self, args: List[str]):
        """Handle subset check command."""
        if len(args) != 2:
            print("❌ Usage: subset <set1> <set2>")
            return
        
        try:
            result = self.agent.is_subset(args[0], args[1])
            symbol = "⊆" if result else "⊄"
            print(f"🔍 {args[0]} {symbol} {args[1]}: {result}")
        except Exception as e:
            print(f"❌ Error checking subset: {str(e)}")
    
    def analyze_command(self, args: List[str]):
        """Handle analyze command."""
        if len(args) != 2:
            print("❌ Usage: analyze <set1> <set2>")
            return
        
        try:
            analysis = self.agent.analyze_sets_relationship(args[0], args[1])
            print(f"🔬 Analysis of {args[0]} and {args[1]}:")
            print(f"   Relationship: {analysis['relationship']}")
            print(f"   |{args[0]}| = {analysis['set1_cardinality']}")
            print(f"   |{args[1]}| = {analysis['set2_cardinality']}")
            print(f"   |{args[0]} ∪ {args[1]}| = {analysis['union_cardinality']}")
            print(f"   |{args[0]} ∩ {args[1]}| = {analysis['intersection_cardinality']}")
            print(f"   Jaccard similarity: {analysis['jaccard_similarity']:.3f}")
            print(f"   Overlap coefficient: {analysis['overlap_coefficient']:.3f}")
            print(f"   Are disjoint: {analysis['are_disjoint']}")
            print(f"   Are equal: {analysis['are_equal']}")
        except Exception as e:
            print(f"❌ Error analyzing sets: {str(e)}")
    
    def cardinality_command(self, args: List[str]):
        """Handle cardinality command."""
        if len(args) != 1:
            print("❌ Usage: cardinality <name>")
            return
        
        try:
            result = self.agent.cardinality(args[0])
            print(f"📏 |{args[0]}| = {result}")
        except Exception as e:
            print(f"❌ Error getting cardinality: {str(e)}")
    
    def power_set_command(self, args: List[str]):
        """Handle power set command."""
        if len(args) != 1:
            print("❌ Usage: power <name>")
            return
        
        try:
            result = self.agent.power_set(args[0])
            print(f"🔋 Power set of {args[0]}:")
            print(f"   |P({args[0]})| = {len(result)}")
            if len(result) <= 20:  # Only show elements if reasonable size
                sorted_result = sorted(result, key=len)
                for subset in sorted_result:
                    print(f"   {set(subset) if subset else set()}")
            else:
                print(f"   (Too large to display - contains {len(result)} subsets)")
        except Exception as e:
            print(f"❌ Error computing power set: {str(e)}")
    
    def cartesian_product_command(self, args: List[str]):
        """Handle Cartesian product command."""
        if len(args) != 2:
            print("❌ Usage: cartesian <set1> <set2>")
            return
        
        try:
            result = self.agent.cartesian_product(args[0], args[1])
            print(f"✖️ {args[0]} × {args[1]}:")
            print(f"   |{args[0]} × {args[1]}| = {len(result)}")
            if len(result) <= 20:  # Only show elements if reasonable size
                for pair in sorted(result):
                    print(f"   {pair}")
            else:
                print(f"   (Too large to display - contains {len(result)} pairs)")
        except Exception as e:
            print(f"❌ Error computing Cartesian product: {str(e)}")
    
    def export_command(self, args: List[str]):
        """Handle export command."""
        filename = args[0] if args else "sets_export.json"
        try:
            result_file = self.agent.export_sets(filename)
            print(f"💾 Sets exported to {result_file}")
        except Exception as e:
            print(f"❌ Error exporting sets: {str(e)}")
    
    def import_command(self, args: List[str]):
        """Handle import command."""
        if len(args) != 1:
            print("❌ Usage: import <filename>")
            return
        
        try:
            imported_sets = self.agent.import_sets(args[0])
            print(f"📂 Imported {len(imported_sets)} sets: {', '.join(imported_sets)}")
        except Exception as e:
            print(f"❌ Error importing sets: {str(e)}")
    
    def clear_command(self):
        """Handle clear command."""
        confirm = input("⚠️  Are you sure you want to clear all sets? (y/N): ")
        if confirm.lower() in ['y', 'yes']:
            self.agent.clear_all_sets()
            print("🗑️  All sets cleared.")
        else:
            print("❌ Clear operation cancelled.")
    
    def history_command(self):
        """Show operation history."""
        history = self.agent.get_operation_history()
        if not history:
            print("📭 No operations performed yet.")
            return
        
        print("📜 Operation History:")
        for i, operation in enumerate(history, 1):
            print(f"  {i:2d}. {operation}")
    
    def natural_language_command(self, command: str):
        """Handle natural language command."""
        if not command:
            print("❌ Usage: natural <command>")
            print("   Example: natural create set A with elements 1,2,3")
            return
        
        # Update NLI agent to use the same SetAgent instance
        self.nli.agent = self.agent
        result = self.nli.process_command(command)
        print(f"🗣️  {result}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='AI Set Operations Agent')
    parser.add_argument('--version', action='version', version='SetAgent 1.0.0')
    parser.add_argument('--batch', '-b', metavar='FILE', 
                        help='Run commands from file instead of interactive mode')
    
    args = parser.parse_args()
    
    cli = SetAgentCLI()
    
    if args.batch:
        # Batch mode - read commands from file
        try:
            with open(args.batch, 'r') as f:
                commands = f.readlines()
            
            print(f"📖 Running batch commands from {args.batch}")
            for i, command in enumerate(commands, 1):
                command = command.strip()
                if not command or command.startswith('#'):  # Skip empty lines and comments
                    continue
                
                print(f"\n[{i}] {command}")
                cli.process_command(command)
                
        except FileNotFoundError:
            print(f"❌ File not found: {args.batch}")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Error reading batch file: {str(e)}")
            sys.exit(1)
    else:
        # Interactive mode
        cli.run()


if __name__ == "__main__":
    main()
