"""
AI Set Operations Agent
A specialized AI agent for performing set operations and analysis.
"""

import re
import json
from typing import Set, List, Dict, Any, Union, Tuple, Optional
from itertools import product, combinations, permutations
try:
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    from matplotlib_venn import venn2, venn3
    import numpy as np
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False
    print("Warning: matplotlib and matplotlib-venn not available. Visualization features disabled.")
    print("Install with: pip install matplotlib matplotlib-venn")


class SetAgent:
    """
    An AI agent specialized in set operations and analysis.
    
    This agent can:
    - Perform basic and advanced set operations
    - Analyze set relationships
    - Provide mathematical insights
    - Visualize sets and their relationships
    - Parse natural language descriptions of sets
    """
    
    def __init__(self):
        """Initialize the Set Agent with empty sets storage."""
        self.sets_storage = {}  # Store named sets
        self.operation_history = []  # Track operations performed
        
    def create_set(self, name: str, elements: Union[List, Set, str]) -> Set:
        """
        Create a set from various input formats.
        
        Args:
            name: Name to store the set under
            elements: List, set, or string representation of elements
            
        Returns:
            The created set
        """
        if isinstance(elements, str):
            # Parse string representation like "{1, 2, 3}" or "1, 2, 3"
            elements = self._parse_set_string(elements)
        
        if isinstance(elements, list):
            created_set = set(elements)
        elif isinstance(elements, set):
            created_set = elements.copy()
        else:
            raise ValueError("Elements must be a list, set, or string")
            
        self.sets_storage[name] = created_set
        self._log_operation(f"Created set '{name}': {created_set}")
        return created_set
    
    def _parse_set_string(self, set_str: str) -> List:
        """Parse a string representation of a set into a list of elements."""
        # Remove braces and split by comma
        set_str = set_str.strip()
        if set_str.startswith('{') and set_str.endswith('}'):
            set_str = set_str[1:-1]
        
        if not set_str.strip():
            return []
        
        elements = []
        for element in set_str.split(','):
            element = element.strip()
            # Try to convert to appropriate type
            if element.isdigit() or (element.startswith('-') and element[1:].isdigit()):
                elements.append(int(element))
            elif element.replace('.', '').replace('-', '').isdigit():
                elements.append(float(element))
            elif element.lower() in ['true', 'false']:
                elements.append(element.lower() == 'true')
            else:
                # Remove quotes if present
                if (element.startswith('"') and element.endswith('"')) or \
                   (element.startswith("'") and element.endswith("'")):
                    element = element[1:-1]
                elements.append(element)
        
        return elements
    
    def _log_operation(self, operation: str):
        """Log an operation to the history."""
        self.operation_history.append(operation)
    
    # Basic Set Operations
    def union(self, *set_names: str) -> Set:
        """Compute the union of multiple sets."""
        if len(set_names) < 2:
            raise ValueError("Union requires at least 2 sets")
        
        result = set()
        sets_used = []
        for name in set_names:
            if name in self.sets_storage:
                result = result.union(self.sets_storage[name])
                sets_used.append(name)
            else:
                raise KeyError(f"Set '{name}' not found")
        
        self._log_operation(f"Union of {sets_used}: {result}")
        return result
    
    def intersection(self, *set_names: str) -> Set:
        """Compute the intersection of multiple sets."""
        if len(set_names) < 2:
            raise ValueError("Intersection requires at least 2 sets")
        
        result = self.sets_storage[set_names[0]].copy()
        sets_used = [set_names[0]]
        
        for name in set_names[1:]:
            if name in self.sets_storage:
                result = result.intersection(self.sets_storage[name])
                sets_used.append(name)
            else:
                raise KeyError(f"Set '{name}' not found")
        
        self._log_operation(f"Intersection of {sets_used}: {result}")
        return result
    
    def difference(self, set1_name: str, set2_name: str) -> Set:
        """Compute the difference of two sets (set1 - set2)."""
        if set1_name not in self.sets_storage or set2_name not in self.sets_storage:
            raise KeyError("One or both sets not found")
        
        result = self.sets_storage[set1_name].difference(self.sets_storage[set2_name])
        self._log_operation(f"Difference {set1_name} - {set2_name}: {result}")
        return result
    
    def symmetric_difference(self, set1_name: str, set2_name: str) -> Set:
        """Compute the symmetric difference of two sets."""
        if set1_name not in self.sets_storage or set2_name not in self.sets_storage:
            raise KeyError("One or both sets not found")
        
        result = self.sets_storage[set1_name].symmetric_difference(self.sets_storage[set2_name])
        self._log_operation(f"Symmetric difference {set1_name} ⊕ {set2_name}: {result}")
        return result
    
    def complement(self, set_name: str, universal_set_name: str) -> Set:
        """Compute the complement of a set with respect to a universal set."""
        if set_name not in self.sets_storage or universal_set_name not in self.sets_storage:
            raise KeyError("One or both sets not found")
        
        result = self.sets_storage[universal_set_name].difference(self.sets_storage[set_name])
        self._log_operation(f"Complement of {set_name} w.r.t. {universal_set_name}: {result}")
        return result
    
    # Advanced Set Operations
    def cartesian_product(self, set1_name: str, set2_name: str) -> Set[Tuple]:
        """Compute the Cartesian product of two sets."""
        if set1_name not in self.sets_storage or set2_name not in self.sets_storage:
            raise KeyError("One or both sets not found")
        
        set1 = self.sets_storage[set1_name]
        set2 = self.sets_storage[set2_name]
        result = set(product(set1, set2))
        
        self._log_operation(f"Cartesian product {set1_name} × {set2_name}: {len(result)} pairs")
        return result
    
    def power_set(self, set_name: str) -> Set[Tuple]:
        """Compute the power set of a given set."""
        if set_name not in self.sets_storage:
            raise KeyError(f"Set '{set_name}' not found")
        
        original_set = list(self.sets_storage[set_name])
        result = set()
        
        for i in range(len(original_set) + 1):
            for subset in combinations(original_set, i):
                result.add(tuple(sorted(subset)))
        
        self._log_operation(f"Power set of {set_name}: {len(result)} subsets")
        return result
    
    # Set Analysis
    def is_subset(self, set1_name: str, set2_name: str) -> bool:
        """Check if set1 is a subset of set2."""
        if set1_name not in self.sets_storage or set2_name not in self.sets_storage:
            raise KeyError("One or both sets not found")
        
        result = self.sets_storage[set1_name].issubset(self.sets_storage[set2_name])
        self._log_operation(f"{set1_name} ⊆ {set2_name}: {result}")
        return result
    
    def is_superset(self, set1_name: str, set2_name: str) -> bool:
        """Check if set1 is a superset of set2."""
        return self.is_subset(set2_name, set1_name)
    
    def is_disjoint(self, set1_name: str, set2_name: str) -> bool:
        """Check if two sets are disjoint (have no common elements)."""
        if set1_name not in self.sets_storage or set2_name not in self.sets_storage:
            raise KeyError("One or both sets not found")
        
        result = self.sets_storage[set1_name].isdisjoint(self.sets_storage[set2_name])
        self._log_operation(f"{set1_name} and {set2_name} are disjoint: {result}")
        return result
    
    def cardinality(self, set_name: str) -> int:
        """Get the cardinality (size) of a set."""
        if set_name not in self.sets_storage:
            raise KeyError(f"Set '{set_name}' not found")
        
        result = len(self.sets_storage[set_name])
        self._log_operation(f"Cardinality of {set_name}: {result}")
        return result
    
    def analyze_sets_relationship(self, set1_name: str, set2_name: str) -> Dict[str, Any]:
        """Provide comprehensive analysis of relationship between two sets."""
        if set1_name not in self.sets_storage or set2_name not in self.sets_storage:
            raise KeyError("One or both sets not found")
        
        set1 = self.sets_storage[set1_name]
        set2 = self.sets_storage[set2_name]
        
        analysis = {
            'set1_name': set1_name,
            'set2_name': set2_name,
            'set1_cardinality': len(set1),
            'set2_cardinality': len(set2),
            'union_cardinality': len(set1.union(set2)),
            'intersection_cardinality': len(set1.intersection(set2)),
            'is_set1_subset_of_set2': set1.issubset(set2),
            'is_set2_subset_of_set1': set2.issubset(set1),
            'are_equal': set1 == set2,
            'are_disjoint': set1.isdisjoint(set2),
            'jaccard_similarity': self._jaccard_similarity(set1, set2),
            'overlap_coefficient': self._overlap_coefficient(set1, set2),
        }
        
        # Determine relationship type
        if analysis['are_equal']:
            analysis['relationship'] = 'equal'
        elif analysis['is_set1_subset_of_set2'] and not analysis['are_equal']:
            analysis['relationship'] = 'set1_proper_subset_of_set2'
        elif analysis['is_set2_subset_of_set1'] and not analysis['are_equal']:
            analysis['relationship'] = 'set2_proper_subset_of_set1'
        elif analysis['are_disjoint']:
            analysis['relationship'] = 'disjoint'
        else:
            analysis['relationship'] = 'overlapping'
        
        self._log_operation(f"Analyzed relationship between {set1_name} and {set2_name}")
        return analysis
    
    def _jaccard_similarity(self, set1: Set, set2: Set) -> float:
        """Calculate Jaccard similarity coefficient."""
        union_size = len(set1.union(set2))
        if union_size == 0:
            return 1.0 if len(set1) == 0 and len(set2) == 0 else 0.0
        return len(set1.intersection(set2)) / union_size
    
    def _overlap_coefficient(self, set1: Set, set2: Set) -> float:
        """Calculate overlap coefficient."""
        min_size = min(len(set1), len(set2))
        if min_size == 0:
            return 0.0
        return len(set1.intersection(set2)) / min_size
    
    # Utility Methods
    def list_sets(self) -> Dict[str, Set]:
        """List all stored sets."""
        return self.sets_storage.copy()
    
    def get_set(self, name: str) -> Set:
        """Get a specific set by name."""
        if name not in self.sets_storage:
            raise KeyError(f"Set '{name}' not found")
        return self.sets_storage[name].copy()
    
    def delete_set(self, name: str) -> bool:
        """Delete a set from storage."""
        if name in self.sets_storage:
            del self.sets_storage[name]
            self._log_operation(f"Deleted set '{name}'")
            return True
        return False
    
    def clear_all_sets(self):
        """Clear all stored sets."""
        self.sets_storage.clear()
        self._log_operation("Cleared all sets")
    
    def get_operation_history(self) -> List[str]:
        """Get the history of operations performed."""
        return self.operation_history.copy()
    
    def clear_history(self):
        """Clear the operation history."""
        self.operation_history.clear()
    
    # Visualization Methods
    def visualize_sets(self, set_names: List[str], title: str = "Set Visualization"):
        """
        Visualize sets using Venn diagrams (works for 2-3 sets).
        """
        if not HAS_MATPLOTLIB:
            self._log_operation("Visualization skipped - matplotlib not available")
            return "Visualization requires matplotlib and matplotlib-venn. Install with: pip install matplotlib matplotlib-venn"
        
        if len(set_names) < 2 or len(set_names) > 3:
            raise ValueError("Visualization supports 2-3 sets only")
        
        # Verify all sets exist
        for name in set_names:
            if name not in self.sets_storage:
                raise KeyError(f"Set '{name}' not found")
        
        plt.figure(figsize=(10, 8))
        
        if len(set_names) == 2:
            set1 = self.sets_storage[set_names[0]]
            set2 = self.sets_storage[set_names[1]]
            
            venn2([set1, set2], set_names)
            
        elif len(set_names) == 3:
            set1 = self.sets_storage[set_names[0]]
            set2 = self.sets_storage[set_names[1]]
            set3 = self.sets_storage[set_names[2]]
            
            venn3([set1, set2, set3], set_names)
        
        plt.title(title)
        plt.tight_layout()
        
        # Save the plot
        filename = f"set_visualization_{len(set_names)}_sets.png"
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.show()
        
        self._log_operation(f"Visualized sets: {set_names}")
        return filename
    
    def export_sets(self, filename: str = "sets_export.json"):
        """Export all sets to a JSON file."""
        # Convert sets to lists for JSON serialization
        exportable_sets = {}
        for name, set_obj in self.sets_storage.items():
            exportable_sets[name] = list(set_obj)
        
        with open(filename, 'w') as f:
            json.dump(exportable_sets, f, indent=2)
        
        self._log_operation(f"Exported sets to {filename}")
        return filename
    
    def import_sets(self, filename: str):
        """Import sets from a JSON file."""
        with open(filename, 'r') as f:
            imported_data = json.load(f)
        
        for name, elements in imported_data.items():
            self.sets_storage[name] = set(elements)
        
        self._log_operation(f"Imported sets from {filename}")
        return list(imported_data.keys())


# Natural Language Interface
class SetAgentNLI:
    """
    Natural Language Interface for the Set Agent.
    Allows interaction using natural language commands.
    """
    
    def __init__(self):
        self.agent = SetAgent()
        self.command_patterns = {
            r'create set (\w+) with elements (.+)': self._create_set_command,
            r'union of (.+)': self._union_command,
            r'intersection of (.+)': self._intersection_command,
            r'difference between (\w+) and (\w+)': self._difference_command,
            r'is (\w+) subset of (\w+)': self._subset_command,
            r'analyze (\w+) and (\w+)': self._analyze_command,
            r'show all sets': self._show_sets_command,
        }
    
    def process_command(self, command: str) -> str:
        """Process a natural language command."""
        command = command.lower().strip()
        
        for pattern, handler in self.command_patterns.items():
            match = re.match(pattern, command)
            if match:
                try:
                    return handler(match.groups())
                except Exception as e:
                    return f"Error: {str(e)}"
        
        return "Command not recognized. Please try rephrasing or use the help command."
    
    def _create_set_command(self, groups):
        name, elements_str = groups
        self.agent.create_set(name, elements_str)
        return f"Created set '{name}' with elements: {self.agent.get_set(name)}"
    
    def _union_command(self, groups):
        set_names = [name.strip() for name in groups[0].split(' and ')]
        result = self.agent.union(*set_names)
        return f"Union result: {result}"
    
    def _intersection_command(self, groups):
        set_names = [name.strip() for name in groups[0].split(' and ')]
        result = self.agent.intersection(*set_names)
        return f"Intersection result: {result}"
    
    def _difference_command(self, groups):
        set1, set2 = groups
        result = self.agent.difference(set1, set2)
        return f"Difference ({set1} - {set2}): {result}"
    
    def _subset_command(self, groups):
        set1, set2 = groups
        result = self.agent.is_subset(set1, set2)
        return f"Is {set1} a subset of {set2}? {result}"
    
    def _analyze_command(self, groups):
        set1, set2 = groups
        analysis = self.agent.analyze_sets_relationship(set1, set2)
        return f"Analysis of {set1} and {set2}:\n" + \
               f"Relationship: {analysis['relationship']}\n" + \
               f"Jaccard similarity: {analysis['jaccard_similarity']:.3f}\n" + \
               f"Overlap coefficient: {analysis['overlap_coefficient']:.3f}"
    
    def _show_sets_command(self, groups):
        sets = self.agent.list_sets()
        if not sets:
            return "No sets stored."
        
        result = "Stored sets:\n"
        for name, set_obj in sets.items():
            result += f"  {name}: {set_obj}\n"
        return result.strip()


if __name__ == "__main__":
    # Example usage
    agent = SetAgent()
    
    # Create some example sets
    agent.create_set("A", [1, 2, 3, 4, 5])
    agent.create_set("B", [4, 5, 6, 7, 8])
    agent.create_set("C", [1, 3, 5, 7, 9])
    
    print("Created sets:")
    print("A:", agent.get_set("A"))
    print("B:", agent.get_set("B"))
    print("C:", agent.get_set("C"))
    print()
    
    # Perform operations
    print("Union A ∪ B:", agent.union("A", "B"))
    print("Intersection A ∩ B:", agent.intersection("A", "B"))
    print("Difference A - B:", agent.difference("A", "B"))
    print("Symmetric difference A ⊕ B:", agent.symmetric_difference("A", "B"))
    print()
    
    # Analysis
    analysis = agent.analyze_sets_relationship("A", "B")
    print("Analysis of A and B:")
    print(f"Relationship: {analysis['relationship']}")
    print(f"Jaccard similarity: {analysis['jaccard_similarity']:.3f}")
    print(f"Are disjoint: {analysis['are_disjoint']}")
    print()
    
    # Natural Language Interface
    nli = SetAgentNLI()
    print("Natural Language Commands:")
    print(nli.process_command("create set D with elements 2, 4, 6, 8"))
    print(nli.process_command("union of A and D"))
    print(nli.process_command("is A subset of B"))
