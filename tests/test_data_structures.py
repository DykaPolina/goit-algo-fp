"""
Tests for data structures module functionality.
"""

import pytest
from cli_app.modules.data_structures import (
    SinglyLinkedList, ListNode, reverse_linked_list,
    insertion_sort_linked_list, merge_sorted_linked_lists,
    DataStructuresModule
)


class TestListNode:
    """Test ListNode class."""
    
    def test_list_node_creation(self):
        """Test ListNode creation."""
        node = ListNode(5)
        assert node.data == 5
        assert node.next is None
    
    def test_list_node_with_next(self):
        """Test ListNode with next pointer."""
        next_node = ListNode(10)
        node = ListNode(5, next_node)
        assert node.data == 5
        assert node.next == next_node


class TestSinglyLinkedList:
    """Test SinglyLinkedList class."""
    
    def test_empty_list_creation(self):
        """Test creating an empty linked list."""
        ll = SinglyLinkedList()
        assert ll.head is None
        assert len(ll) == 0
        assert str(ll) == "[]"
    
    def test_append_single_element(self):
        """Test appending a single element."""
        ll = SinglyLinkedList()
        ll.append(5)
        assert ll.head.data == 5
        assert ll.head.next is None
        assert len(ll) == 1
        assert str(ll) == "5"
    
    def test_append_multiple_elements(self):
        """Test appending multiple elements."""
        ll = SinglyLinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert len(ll) == 3
        assert str(ll) == "1 -> 2 -> 3"
        assert ll.to_list() == [1, 2, 3]
    
    def test_prepend_element(self):
        """Test prepending an element."""
        ll = SinglyLinkedList()
        ll.append(2)
        ll.append(3)
        ll.prepend(1)
        assert str(ll) == "1 -> 2 -> 3"
        assert len(ll) == 3
    
    def test_insert_at_beginning(self):
        """Test inserting at the beginning."""
        ll = SinglyLinkedList()
        ll.append(2)
        ll.append(3)
        ll.insert_at(0, 1)
        assert str(ll) == "1 -> 2 -> 3"
    
    def test_insert_at_middle(self):
        """Test inserting in the middle."""
        ll = SinglyLinkedList()
        ll.append(1)
        ll.append(3)
        ll.insert_at(1, 2)
        assert str(ll) == "1 -> 2 -> 3"
    
    def test_insert_at_end(self):
        """Test inserting at the end."""
        ll = SinglyLinkedList()
        ll.append(1)
        ll.append(2)
        ll.insert_at(2, 3)
        assert str(ll) == "1 -> 2 -> 3"
    
    def test_insert_at_invalid_index(self):
        """Test inserting at invalid index."""
        ll = SinglyLinkedList()
        ll.append(1)
        
        with pytest.raises(IndexError):
            ll.insert_at(-1, 0)
        
        with pytest.raises(IndexError):
            ll.insert_at(2, 3)
    
    def test_delete_at_beginning(self):
        """Test deleting at the beginning."""
        ll = SinglyLinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        
        data = ll.delete_at(0)
        assert data == 1
        assert str(ll) == "2 -> 3"
        assert len(ll) == 2
    
    def test_delete_at_middle(self):
        """Test deleting in the middle."""
        ll = SinglyLinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        
        data = ll.delete_at(1)
        assert data == 2
        assert str(ll) == "1 -> 3"
    
    def test_delete_at_invalid_index(self):
        """Test deleting at invalid index."""
        ll = SinglyLinkedList()
        ll.append(1)
        
        with pytest.raises(IndexError):
            ll.delete_at(-1)
        
        with pytest.raises(IndexError):
            ll.delete_at(1)
    
    def test_get_element(self):
        """Test getting element at index."""
        ll = SinglyLinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        
        assert ll.get(0) == 1
        assert ll.get(1) == 2
        assert ll.get(2) == 3
    
    def test_get_invalid_index(self):
        """Test getting element at invalid index."""
        ll = SinglyLinkedList()
        ll.append(1)
        
        with pytest.raises(IndexError):
            ll.get(-1)
        
        with pytest.raises(IndexError):
            ll.get(1)
    
    def test_from_list(self):
        """Test creating linked list from Python list."""
        ll = SinglyLinkedList()
        ll.from_list([1, 2, 3, 4, 5])
        assert str(ll) == "1 -> 2 -> 3 -> 4 -> 5"
        assert len(ll) == 5


class TestReverseLinkedList:
    """Test reverse_linked_list function."""
    
    def test_reverse_empty_list(self):
        """Test reversing an empty list."""
        ll = SinglyLinkedList()
        reversed_ll = reverse_linked_list(ll)
        assert str(reversed_ll) == "[]"
        assert str(ll) == "[]"  # Original unchanged
    
    def test_reverse_single_element(self):
        """Test reversing a single element list."""
        ll = SinglyLinkedList()
        ll.append(5)
        reversed_ll = reverse_linked_list(ll)
        assert str(reversed_ll) == "5"
        assert str(ll) == "5"  # Original unchanged
    
    def test_reverse_multiple_elements(self):
        """Test reversing a multiple element list."""
        ll = SinglyLinkedList()
        ll.from_list([1, 2, 3, 4, 5])
        reversed_ll = reverse_linked_list(ll)
        assert str(reversed_ll) == "5 -> 4 -> 3 -> 2 -> 1"
        assert str(ll) == "1 -> 2 -> 3 -> 4 -> 5"  # Original unchanged


class TestInsertionSortLinkedList:
    """Test insertion_sort_linked_list function."""
    
    def test_sort_empty_list(self):
        """Test sorting an empty list."""
        ll = SinglyLinkedList()
        sorted_ll = insertion_sort_linked_list(ll)
        assert str(sorted_ll) == "[]"
        assert str(ll) == "[]"  # Original unchanged
    
    def test_sort_single_element(self):
        """Test sorting a single element list."""
        ll = SinglyLinkedList()
        ll.append(5)
        sorted_ll = insertion_sort_linked_list(ll)
        assert str(sorted_ll) == "5"
        assert str(ll) == "5"  # Original unchanged
    
    def test_sort_already_sorted(self):
        """Test sorting an already sorted list."""
        ll = SinglyLinkedList()
        ll.from_list([1, 2, 3, 4, 5])
        sorted_ll = insertion_sort_linked_list(ll)
        assert str(sorted_ll) == "1 -> 2 -> 3 -> 4 -> 5"
        assert str(ll) == "1 -> 2 -> 3 -> 4 -> 5"  # Original unchanged
    
    def test_sort_reverse_sorted(self):
        """Test sorting a reverse sorted list."""
        ll = SinglyLinkedList()
        ll.from_list([5, 4, 3, 2, 1])
        sorted_ll = insertion_sort_linked_list(ll)
        assert str(sorted_ll) == "1 -> 2 -> 3 -> 4 -> 5"
        assert str(ll) == "5 -> 4 -> 3 -> 2 -> 1"  # Original unchanged
    
    def test_sort_random_order(self):
        """Test sorting a randomly ordered list."""
        ll = SinglyLinkedList()
        ll.from_list([5, 2, 8, 1, 9, 3])
        sorted_ll = insertion_sort_linked_list(ll)
        assert str(sorted_ll) == "1 -> 2 -> 3 -> 5 -> 8 -> 9"
        assert str(ll) == "5 -> 2 -> 8 -> 1 -> 9 -> 3"  # Original unchanged


class TestMergeSortedLinkedLists:
    """Test merge_sorted_linked_lists function."""
    
    def test_merge_empty_lists(self):
        """Test merging two empty lists."""
        list1 = SinglyLinkedList()
        list2 = SinglyLinkedList()
        merged = merge_sorted_linked_lists(list1, list2)
        assert str(merged) == "[]"
    
    def test_merge_one_empty_list(self):
        """Test merging with one empty list."""
        list1 = SinglyLinkedList()
        list1.from_list([1, 3, 5])
        list2 = SinglyLinkedList()
        
        merged = merge_sorted_linked_lists(list1, list2)
        assert str(merged) == "1 -> 3 -> 5"
        
        merged = merge_sorted_linked_lists(list2, list1)
        assert str(merged) == "1 -> 3 -> 5"
    
    def test_merge_equal_length_lists(self):
        """Test merging two equal length sorted lists."""
        list1 = SinglyLinkedList()
        list1.from_list([1, 3, 5])
        list2 = SinglyLinkedList()
        list2.from_list([2, 4, 6])
        
        merged = merge_sorted_linked_lists(list1, list2)
        assert str(merged) == "1 -> 2 -> 3 -> 4 -> 5 -> 6"
        assert str(list1) == "1 -> 3 -> 5"  # Original unchanged
        assert str(list2) == "2 -> 4 -> 6"  # Original unchanged
    
    def test_merge_different_length_lists(self):
        """Test merging lists of different lengths."""
        list1 = SinglyLinkedList()
        list1.from_list([1, 3, 5, 7])
        list2 = SinglyLinkedList()
        list2.from_list([2, 4])
        
        merged = merge_sorted_linked_lists(list1, list2)
        assert str(merged) == "1 -> 2 -> 3 -> 4 -> 5 -> 7"
    
    def test_merge_with_duplicates(self):
        """Test merging lists with duplicate values."""
        list1 = SinglyLinkedList()
        list1.from_list([1, 3, 5])
        list2 = SinglyLinkedList()
        list2.from_list([2, 3, 4])
        
        merged = merge_sorted_linked_lists(list1, list2)
        assert str(merged) == "1 -> 2 -> 3 -> 3 -> 4 -> 5"


class TestDataStructuresModule:
    """Test DataStructuresModule class."""
    
    def test_module_initialization(self):
        """Test module initialization."""
        module = DataStructuresModule()
        assert module.name == "data-structures"
        assert "singly linked list" in module.description.lower()
        assert module.version == "1.0.0"
    
    def test_module_argument_parser(self):
        """Test module argument parser creation."""
        module = DataStructuresModule()
        parser = module.get_argument_parser()
        
        # Test that subparsers are created
        assert hasattr(parser, '_subparsers')
    
    def test_validate_arguments_valid(self):
        """Test argument validation with valid input."""
        module = DataStructuresModule()
        
        # Create mock args
        class MockArgs:
            def __init__(self):
                self.values = "1,2,3"
                self.list1 = "1,3,5"
                self.list2 = "2,4,6"
        
        args = MockArgs()
        # Should not raise any exception
        module.validate_arguments(args)
    
    def test_validate_arguments_invalid(self):
        """Test argument validation with invalid input."""
        module = DataStructuresModule()
        
        # Create mock args with invalid values
        class MockArgs:
            def __init__(self):
                self.values = "1,abc,3"
        
        args = MockArgs()
        
        with pytest.raises(ValueError, match="Values must be comma-separated integers"):
            module.validate_arguments(args)
