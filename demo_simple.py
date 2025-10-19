#!/usr/bin/env python3
"""
Simple demonstration of the Set Operations Agent
Run this to see the agent in action with basic examples.
"""

from set_agent import SetAgent, SetAgentNLI

def main():
    print("🔢 AI SET OPERATIONS AGENT - Demo 🔢")
    print("=" * 50)
    
    # Create the agent
    agent = SetAgent()
    
    print("\n1. Creating Sets")
    print("-" * 20)
    
    # Create some example sets
    agent.create_set("Numbers", [1, 2, 3, 4, 5])
    agent.create_set("Evens", [2, 4, 6, 8])
    agent.create_set("Primes", [2, 3, 5, 7, 11])
    
    print("Created sets:")
    for name, set_obj in agent.list_sets().items():
        print(f"  {name}: {set_obj}")
    
    print("\n2. Basic Operations")
    print("-" * 20)
    
    # Union
    union_result = agent.union("Numbers", "Evens")
    print(f"Numbers ∪ Evens = {union_result}")
    
    # Intersection
    intersection_result = agent.intersection("Numbers", "Primes")
    print(f"Numbers ∩ Primes = {intersection_result}")
    
    # Difference
    difference_result = agent.difference("Primes", "Numbers")
    print(f"Primes - Numbers = {difference_result}")
    
    print("\n3. Set Analysis")
    print("-" * 20)
    
    # Check relationships
    is_subset = agent.is_subset("Evens", "Numbers")
    print(f"Are Evens ⊆ Numbers? {is_subset}")
    
    are_disjoint = agent.is_disjoint("Numbers", "Evens")
    print(f"Are Numbers and Evens disjoint? {are_disjoint}")
    
    # Comprehensive analysis
    analysis = agent.analyze_sets_relationship("Numbers", "Primes")
    print(f"\nNumbers vs Primes Analysis:")
    print(f"  Relationship: {analysis['relationship']}")
    print(f"  Jaccard similarity: {analysis['jaccard_similarity']:.3f}")
    print(f"  Overlap coefficient: {analysis['overlap_coefficient']:.3f}")
    
    print("\n4. Advanced Operations")
    print("-" * 20)
    
    # Power set (for small set)
    agent.create_set("Small", [1, 2])
    power_set = agent.power_set("Small")
    print(f"Power set of {agent.get_set('Small')}: {power_set}")
    
    # Cartesian product
    agent.create_set("Colors", ["red", "blue"])
    cartesian = agent.cartesian_product("Small", "Colors")
    print(f"Small × Colors: {cartesian}")
    
    print("\n5. Natural Language Interface")
    print("-" * 30)
    
    # Create NLI
    nli = SetAgentNLI()
    nli.agent = agent  # Use same agent instance
    
    # Test NL commands
    commands = [
        "create set vowels with elements a,e,i,o,u",
        "create set consonants with elements b,c,d,f,g",
        "union of vowels and consonants",
        "is vowels subset of consonants",
        "analyze vowels and consonants"
    ]
    
    for cmd in commands:
        print(f"Command: {cmd}")
        result = nli.process_command(cmd)
        print(f"Result: {result}")
        print()
    
    print("\n6. Mathematical Properties Verification")
    print("-" * 40)
    
    # Test De Morgan's Law: (A ∪ B)' = A' ∩ B'
    agent.create_set("A", [1, 2, 3])
    agent.create_set("B", [3, 4, 5])
    agent.create_set("Universal", [1, 2, 3, 4, 5, 6, 7, 8])
    
    # Left side: (A ∪ B)'
    ab_union = agent.union("A", "B")
    agent.create_set("AB_Union", ab_union)
    left_side = agent.complement("AB_Union", "Universal")
    
    # Right side: A' ∩ B'
    a_comp = agent.complement("A", "Universal")
    b_comp = agent.complement("B", "Universal")
    agent.create_set("A_Comp", a_comp)
    agent.create_set("B_Comp", b_comp)
    right_side = agent.intersection("A_Comp", "B_Comp")
    
    print("De Morgan's Law Verification:")
    print(f"  A = {agent.get_set('A')}")
    print(f"  B = {agent.get_set('B')}")
    print(f"  Universal = {agent.get_set('Universal')}")
    print(f"  (A ∪ B)' = {left_side}")
    print(f"  A' ∩ B' = {right_side}")
    print(f"  De Morgan's Law holds: {left_side == right_side}")
    
    print("\n7. Operation History")
    print("-" * 20)
    
    history = agent.get_operation_history()
    print(f"Total operations performed: {len(history)}")
    print("Last 5 operations:")
    for op in history[-5:]:
        print(f"  • {op}")
    
    print(f"\n✅ Demo completed! The Set Agent performed {len(history)} operations.")
    print("🔧 Try running the interactive CLI: python3 set_agent_cli.py")


if __name__ == "__main__":
    main()
