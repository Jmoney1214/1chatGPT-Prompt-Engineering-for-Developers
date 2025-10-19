"""
Test Suite for Set Operations Agent
"""

import unittest
import tempfile
import os
import json
from set_agent import SetAgent, SetAgentNLI


class TestSetAgent(unittest.TestCase):
    """Test cases for the SetAgent class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.agent = SetAgent()
    
    def test_create_set_from_list(self):
        """Test creating a set from a list."""
        result = self.agent.create_set("test", [1, 2, 3, 4])
        expected = {1, 2, 3, 4}
        self.assertEqual(result, expected)
        self.assertEqual(self.agent.get_set("test"), expected)
    
    def test_create_set_from_string(self):
        """Test creating a set from string representation."""
        result = self.agent.create_set("test", "1, 2, 3, 4")
        expected = {1, 2, 3, 4}
        self.assertEqual(result, expected)
    
    def test_create_set_with_braces(self):
        """Test creating a set from string with braces."""
        result = self.agent.create_set("test", "{1, 2, 3, 4}")
        expected = {1, 2, 3, 4}
        self.assertEqual(result, expected)
    
    def test_create_set_mixed_types(self):
        """Test creating a set with mixed data types."""
        result = self.agent.create_set("test", "1, hello, 2.5, true")
        expected = {1, "hello", 2.5, True}
        self.assertEqual(result, expected)
    
    def test_union_basic(self):
        """Test basic union operation."""
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("B", [3, 4, 5])
        result = self.agent.union("A", "B")
        expected = {1, 2, 3, 4, 5}
        self.assertEqual(result, expected)
    
    def test_union_multiple_sets(self):
        """Test union with multiple sets."""
        self.agent.create_set("A", [1, 2])
        self.agent.create_set("B", [2, 3])
        self.agent.create_set("C", [3, 4])
        result = self.agent.union("A", "B", "C")
        expected = {1, 2, 3, 4}
        self.assertEqual(result, expected)
    
    def test_intersection_basic(self):
        """Test basic intersection operation."""
        self.agent.create_set("A", [1, 2, 3, 4])
        self.agent.create_set("B", [3, 4, 5, 6])
        result = self.agent.intersection("A", "B")
        expected = {3, 4}
        self.assertEqual(result, expected)
    
    def test_intersection_empty_result(self):
        """Test intersection with no common elements."""
        self.agent.create_set("A", [1, 2])
        self.agent.create_set("B", [3, 4])
        result = self.agent.intersection("A", "B")
        expected = set()
        self.assertEqual(result, expected)
    
    def test_difference(self):
        """Test set difference operation."""
        self.agent.create_set("A", [1, 2, 3, 4])
        self.agent.create_set("B", [3, 4, 5, 6])
        result = self.agent.difference("A", "B")
        expected = {1, 2}
        self.assertEqual(result, expected)
    
    def test_symmetric_difference(self):
        """Test symmetric difference operation."""
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("B", [3, 4, 5])
        result = self.agent.symmetric_difference("A", "B")
        expected = {1, 2, 4, 5}
        self.assertEqual(result, expected)
    
    def test_complement(self):
        """Test complement operation."""
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("U", [1, 2, 3, 4, 5, 6])
        result = self.agent.complement("A", "U")
        expected = {4, 5, 6}
        self.assertEqual(result, expected)
    
    def test_cartesian_product(self):
        """Test Cartesian product operation."""
        self.agent.create_set("A", [1, 2])
        self.agent.create_set("B", ["a", "b"])
        result = self.agent.cartesian_product("A", "B")
        expected = {(1, "a"), (1, "b"), (2, "a"), (2, "b")}
        self.assertEqual(result, expected)
    
    def test_power_set_small(self):
        """Test power set with small set."""
        self.agent.create_set("A", [1, 2])
        result = self.agent.power_set("A")
        expected = {(), (1,), (2,), (1, 2)}
        self.assertEqual(result, expected)
    
    def test_is_subset_true(self):
        """Test subset check - positive case."""
        self.agent.create_set("A", [1, 2])
        self.agent.create_set("B", [1, 2, 3, 4])
        result = self.agent.is_subset("A", "B")
        self.assertTrue(result)
    
    def test_is_subset_false(self):
        """Test subset check - negative case."""
        self.agent.create_set("A", [1, 2, 5])
        self.agent.create_set("B", [1, 2, 3, 4])
        result = self.agent.is_subset("A", "B")
        self.assertFalse(result)
    
    def test_is_superset(self):
        """Test superset check."""
        self.agent.create_set("A", [1, 2, 3, 4])
        self.agent.create_set("B", [2, 3])
        result = self.agent.is_superset("A", "B")
        self.assertTrue(result)
    
    def test_is_disjoint_true(self):
        """Test disjoint check - positive case."""
        self.agent.create_set("A", [1, 2])
        self.agent.create_set("B", [3, 4])
        result = self.agent.is_disjoint("A", "B")
        self.assertTrue(result)
    
    def test_is_disjoint_false(self):
        """Test disjoint check - negative case."""
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("B", [3, 4, 5])
        result = self.agent.is_disjoint("A", "B")
        self.assertFalse(result)
    
    def test_cardinality(self):
        """Test cardinality calculation."""
        self.agent.create_set("A", [1, 2, 3, 4, 5])
        result = self.agent.cardinality("A")
        self.assertEqual(result, 5)
    
    def test_analyze_sets_relationship_equal(self):
        """Test relationship analysis for equal sets."""
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("B", [1, 2, 3])
        analysis = self.agent.analyze_sets_relationship("A", "B")
        self.assertEqual(analysis['relationship'], 'equal')
        self.assertTrue(analysis['are_equal'])
        self.assertEqual(analysis['jaccard_similarity'], 1.0)
    
    def test_analyze_sets_relationship_disjoint(self):
        """Test relationship analysis for disjoint sets."""
        self.agent.create_set("A", [1, 2])
        self.agent.create_set("B", [3, 4])
        analysis = self.agent.analyze_sets_relationship("A", "B")
        self.assertEqual(analysis['relationship'], 'disjoint')
        self.assertTrue(analysis['are_disjoint'])
        self.assertEqual(analysis['jaccard_similarity'], 0.0)
    
    def test_analyze_sets_relationship_subset(self):
        """Test relationship analysis for subset relationship."""
        self.agent.create_set("A", [1, 2])
        self.agent.create_set("B", [1, 2, 3, 4])
        analysis = self.agent.analyze_sets_relationship("A", "B")
        self.assertEqual(analysis['relationship'], 'set1_proper_subset_of_set2')
        self.assertTrue(analysis['is_set1_subset_of_set2'])
    
    def test_export_import_sets(self):
        """Test exporting and importing sets."""
        # Create some test sets
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("B", ["a", "b", "c"])
        
        # Export to temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_filename = f.name
        
        try:
            # Export sets
            result_filename = self.agent.export_sets(temp_filename)
            self.assertEqual(result_filename, temp_filename)
            self.assertTrue(os.path.exists(temp_filename))
            
            # Clear sets and import back
            self.agent.clear_all_sets()
            self.assertEqual(len(self.agent.list_sets()), 0)
            
            imported_sets = self.agent.import_sets(temp_filename)
            self.assertEqual(set(imported_sets), {"A", "B"})
            self.assertEqual(self.agent.get_set("A"), {1, 2, 3})
            self.assertEqual(self.agent.get_set("B"), {"a", "b", "c"})
            
        finally:
            # Clean up
            if os.path.exists(temp_filename):
                os.unlink(temp_filename)
    
    def test_error_handling_nonexistent_set(self):
        """Test error handling for nonexistent sets."""
        with self.assertRaises(KeyError):
            self.agent.union("A", "B")  # Neither set exists
        
        with self.assertRaises(KeyError):
            self.agent.get_set("nonexistent")
    
    def test_clear_all_sets(self):
        """Test clearing all sets."""
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("B", [4, 5, 6])
        
        self.assertEqual(len(self.agent.list_sets()), 2)
        
        self.agent.clear_all_sets()
        self.assertEqual(len(self.agent.list_sets()), 0)
    
    def test_operation_history(self):
        """Test operation history tracking."""
        self.agent.create_set("A", [1, 2, 3])
        self.agent.create_set("B", [2, 3, 4])
        self.agent.union("A", "B")
        
        history = self.agent.get_operation_history()
        self.assertGreater(len(history), 0)
        
        # Check that operations are logged
        self.assertTrue(any("Created set 'A'" in op for op in history))
        self.assertTrue(any("Union" in op for op in history))


class TestSetAgentNLI(unittest.TestCase):
    """Test cases for the Natural Language Interface."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.nli = SetAgentNLI()
    
    def test_create_set_command(self):
        """Test creating a set via NLI."""
        result = self.nli.process_command("create set A with elements 1,2,3,4")
        self.assertIn("Created set", result)
        self.assertEqual(self.nli.agent.get_set("a"), {1, 2, 3, 4})  # NLI converts to lowercase
    
    def test_union_command(self):
        """Test union command via NLI."""
        self.nli.agent.create_set("a", [1, 2, 3])  # Use lowercase to match NLI behavior
        self.nli.agent.create_set("b", [3, 4, 5])
        
        result = self.nli.process_command("union of a and b")
        self.assertIn("Union result:", result)
    
    def test_subset_command(self):
        """Test subset check via NLI."""
        self.nli.agent.create_set("a", [1, 2])  # Use lowercase to match NLI behavior
        self.nli.agent.create_set("b", [1, 2, 3, 4])
        
        result = self.nli.process_command("is a subset of b")
        self.assertIn("True", result)
    
    def test_analyze_command(self):
        """Test analysis command via NLI."""
        self.nli.agent.create_set("a", [1, 2, 3])  # Use lowercase to match NLI behavior
        self.nli.agent.create_set("b", [2, 3, 4])
        
        result = self.nli.process_command("analyze a and b")
        self.assertIn("Analysis of a and b:", result)
        self.assertIn("Jaccard similarity:", result)
    
    def test_unknown_command(self):
        """Test handling of unknown commands."""
        result = self.nli.process_command("some unknown command")
        self.assertIn("Command not recognized", result)


class TestSetOperationMath(unittest.TestCase):
    """Test mathematical properties of set operations."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.agent = SetAgent()
        self.agent.create_set("A", [1, 2, 3, 4])
        self.agent.create_set("B", [3, 4, 5, 6])
        self.agent.create_set("C", [5, 6, 7, 8])
        self.agent.create_set("U", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
    def test_commutative_property_union(self):
        """Test A ∪ B = B ∪ A."""
        result1 = self.agent.union("A", "B")
        result2 = self.agent.union("B", "A")
        self.assertEqual(result1, result2)
    
    def test_commutative_property_intersection(self):
        """Test A ∩ B = B ∩ A."""
        result1 = self.agent.intersection("A", "B")
        result2 = self.agent.intersection("B", "A")
        self.assertEqual(result1, result2)
    
    def test_associative_property_union(self):
        """Test (A ∪ B) ∪ C = A ∪ (B ∪ C)."""
        # (A ∪ B) ∪ C
        temp1 = self.agent.union("A", "B")
        self.agent.create_set("temp1", temp1)
        result1 = self.agent.union("temp1", "C")
        
        # A ∪ (B ∪ C)
        temp2 = self.agent.union("B", "C")
        self.agent.create_set("temp2", temp2)
        result2 = self.agent.union("A", "temp2")
        
        self.assertEqual(result1, result2)
    
    def test_distributive_property(self):
        """Test A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)."""
        # A ∩ (B ∪ C)
        bc_union = self.agent.union("B", "C")
        self.agent.create_set("bc_union", bc_union)
        left_side = self.agent.intersection("A", "bc_union")
        
        # (A ∩ B) ∪ (A ∩ C)
        ab_intersect = self.agent.intersection("A", "B")
        ac_intersect = self.agent.intersection("A", "C")
        self.agent.create_set("ab_intersect", ab_intersect)
        self.agent.create_set("ac_intersect", ac_intersect)
        right_side = self.agent.union("ab_intersect", "ac_intersect")
        
        self.assertEqual(left_side, right_side)
    
    def test_de_morgan_law_1(self):
        """Test (A ∪ B)' = A' ∩ B' (complement of union equals intersection of complements)."""
        # (A ∪ B)'
        ab_union = self.agent.union("A", "B")
        self.agent.create_set("ab_union", ab_union)
        left_side = self.agent.complement("ab_union", "U")
        
        # A' ∩ B'
        a_complement = self.agent.complement("A", "U")
        b_complement = self.agent.complement("B", "U")
        self.agent.create_set("a_complement", a_complement)
        self.agent.create_set("b_complement", b_complement)
        right_side = self.agent.intersection("a_complement", "b_complement")
        
        self.assertEqual(left_side, right_side)
    
    def test_absorption_law(self):
        """Test A ∪ (A ∩ B) = A (absorption law)."""
        # A ∩ B
        ab_intersect = self.agent.intersection("A", "B")
        self.agent.create_set("ab_intersect", ab_intersect)
        
        # A ∪ (A ∩ B)
        result = self.agent.union("A", "ab_intersect")
        
        self.assertEqual(result, self.agent.get_set("A"))
    
    def test_idempotent_law(self):
        """Test A ∪ A = A and A ∩ A = A."""
        union_result = self.agent.union("A", "A")
        intersect_result = self.agent.intersection("A", "A")
        
        self.assertEqual(union_result, self.agent.get_set("A"))
        self.assertEqual(intersect_result, self.agent.get_set("A"))


if __name__ == '__main__':
    # Run all tests
    unittest.main(verbosity=2)
