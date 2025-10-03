"""
Data Structures Module - Singly Linked List Operations
Implements singly linked list with sorting, reversing, and merging functionality.
"""

import argparse
from typing import Optional, Any, List
from dataclasses import dataclass

from ..core.base_module import BaseModule
from ..core.exceptions import ModuleError


@dataclass
class ListNode:
    """Node class for singly linked list."""
    data: Any
    next: Optional['ListNode'] = None


class SinglyLinkedList:
    """Singly linked list implementation."""
    
    def __init__(self):
        """Initialize an empty linked list."""
        self.head: Optional[ListNode] = None
        self.size: int = 0
    
    def append(self, data: Any) -> None:
        """Add a new node at the end of the list."""
        new_node = ListNode(data)
        
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        
        self.size += 1
    
    def prepend(self, data: Any) -> None:
        """Add a new node at the beginning of the list."""
        new_node = ListNode(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
    
    def insert_at(self, index: int, data: Any) -> None:
        """Insert a new node at the specified index."""
        if index < 0 or index > self.size:
            raise IndexError("Index out of range")
        
        if index == 0:
            self.prepend(data)
            return
        
        new_node = ListNode(data)
        current = self.head
        
        for _ in range(index - 1):
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        self.size += 1
    
    def delete_at(self, index: int) -> Any:
        """Delete node at the specified index and return its data."""
        if index < 0 or index >= self.size:
            raise IndexError("Index out of range")
        
        if index == 0:
            data = self.head.data
            self.head = self.head.next
            self.size -= 1
            return data
        
        current = self.head
        for _ in range(index - 1):
            current = current.next
        
        data = current.next.data
        current.next = current.next.next
        self.size -= 1
        return data
    
    def get(self, index: int) -> Any:
        """Get data at the specified index."""
        if index < 0 or index >= self.size:
            raise IndexError("Index out of range")
        
        current = self.head
        for _ in range(index):
            current = current.next
        
        return current.data
    
    def to_list(self) -> List[Any]:
        """Convert linked list to Python list."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result
    
    def from_list(self, data_list: List[Any]) -> None:
        """Create linked list from Python list."""
        self.head = None
        self.size = 0
        for item in data_list:
            self.append(item)
    
    def __len__(self) -> int:
        """Return the size of the linked list."""
        return self.size
    
    def __str__(self) -> str:
        """String representation of the linked list."""
        if self.head is None:
            return "[]"
        
        result = []
        current = self.head
        while current is not None:
            result.append(str(current.data))
            current = current.next
        
        return " -> ".join(result)


def reverse_linked_list(linked_list: SinglyLinkedList) -> SinglyLinkedList:
    """
    Reverse a singly linked list by changing the references between nodes.
    
    Args:
        linked_list: The linked list to reverse
        
    Returns:
        SinglyLinkedList: A new reversed linked list
    """
    if linked_list.head is None or linked_list.head.next is None:
        return linked_list
    
    # Create a new linked list to avoid modifying the original
    reversed_list = SinglyLinkedList()
    current = linked_list.head
    
    # Traverse the original list and prepend each element to the new list
    while current is not None:
        reversed_list.prepend(current.data)
        current = current.next
    
    return reversed_list


def insertion_sort_linked_list(linked_list: SinglyLinkedList) -> SinglyLinkedList:
    """
    Sort a singly linked list using insertion sort algorithm.
    
    Args:
        linked_list: The linked list to sort
        
    Returns:
        SinglyLinkedList: A new sorted linked list
    """
    if linked_list.head is None or linked_list.head.next is None:
        return linked_list
    
    # Create a new sorted linked list
    sorted_list = SinglyLinkedList()
    current = linked_list.head
    
    while current is not None:
        # Insert current node in the correct position in sorted list
        insert_in_sorted_order(sorted_list, current.data)
        current = current.next
    
    return sorted_list


def insert_in_sorted_order(sorted_list: SinglyLinkedList, data: Any) -> None:
    """
    Insert data in the correct sorted position in the linked list.
    
    Args:
        sorted_list: The sorted linked list
        data: Data to insert
    """
    new_node = ListNode(data)
    
    # If list is empty or data should be at the beginning
    if sorted_list.head is None or data <= sorted_list.head.data:
        new_node.next = sorted_list.head
        sorted_list.head = new_node
        sorted_list.size += 1
        return
    
    # Find the correct position to insert
    current = sorted_list.head
    while current.next is not None and current.next.data < data:
        current = current.next
    
    # Insert the new node
    new_node.next = current.next
    current.next = new_node
    sorted_list.size += 1


def merge_sorted_linked_lists(list1: SinglyLinkedList, list2: SinglyLinkedList) -> SinglyLinkedList:
    """
    Combine two sorted singly linked lists into one sorted list.
    
    Args:
        list1: First sorted linked list
        list2: Second sorted linked list
        
    Returns:
        SinglyLinkedList: A new merged sorted linked list
    """
    merged_list = SinglyLinkedList()
    
    # Handle empty lists
    if list1.head is None:
        return list2
    if list2.head is None:
        return list1
    
    current1 = list1.head
    current2 = list2.head
    
    # Merge the lists by comparing elements
    while current1 is not None and current2 is not None:
        if current1.data <= current2.data:
            merged_list.append(current1.data)
            current1 = current1.next
        else:
            merged_list.append(current2.data)
            current2 = current2.next
    
    # Append remaining elements from list1
    while current1 is not None:
        merged_list.append(current1.data)
        current1 = current1.next
    
    # Append remaining elements from list2
    while current2 is not None:
        merged_list.append(current2.data)
        current2 = current2.next
    
    return merged_list


class DataStructuresModule(BaseModule):
    """Data Structures Module implementation."""
    
    @property
    def name(self) -> str:
        """Module name."""
        return "data-structures"
    
    @property
    def description(self) -> str:
        """Module description."""
        return "Data structures operations: singly linked list sorting, reversing, and merging"
    
    @property
    def version(self) -> str:
        """Module version."""
        return "1.0.0"
    
    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        """Add module-specific arguments."""
        subparsers = parser.add_subparsers(dest="operation", help="Available operations")
        
        # Reverse operation
        reverse_parser = subparsers.add_parser("reverse", help="Reverse a linked list")
        reverse_parser.add_argument(
            "--values",
            type=str,
            required=True,
            help="Comma-separated values to create linked list (e.g., '1,2,3,4,5')"
        )
        
        # Sort operation
        sort_parser = subparsers.add_parser("sort", help="Sort a linked list")
        sort_parser.add_argument(
            "--values",
            type=str,
            required=True,
            help="Comma-separated values to create linked list (e.g., '5,2,8,1,9')"
        )
        sort_parser.add_argument(
            "--algorithm",
            type=str,
            choices=["insertion"],
            default="insertion",
            help="Sorting algorithm to use"
        )
        
        # Merge operation
        merge_parser = subparsers.add_parser("merge", help="Merge two sorted linked lists")
        merge_parser.add_argument(
            "--list1",
            type=str,
            required=True,
            help="Comma-separated values for first sorted list (e.g., '1,3,5,7')"
        )
        merge_parser.add_argument(
            "--list2",
            type=str,
            required=True,
            help="Comma-separated values for second sorted list (e.g., '2,4,6,8')"
        )
        
        # Demo operation
        demo_parser = subparsers.add_parser("demo", help="Run all operations with example data")
    
    def validate_arguments(self, args: argparse.Namespace) -> None:
        """Validate parsed arguments."""
        if hasattr(args, 'values') and args.values:
            # Validate that values can be parsed as integers
            try:
                values = [int(x.strip()) for x in args.values.split(',')]
            except ValueError:
                raise ValueError("Values must be comma-separated integers")
        
        if hasattr(args, 'list1') and args.list1:
            try:
                values = [int(x.strip()) for x in args.list1.split(',')]
            except ValueError:
                raise ValueError("List1 values must be comma-separated integers")
        
        if hasattr(args, 'list2') and args.list2:
            try:
                values = [int(x.strip()) for x in args.list2.split(',')]
            except ValueError:
                raise ValueError("List2 values must be comma-separated integers")
    
    def execute(self, args: argparse.Namespace) -> int:
        """
        Execute Data Structures operations.
        
        Args:
            args: Parsed command line arguments
            
        Returns:
            int: Exit code (0 for success, non-zero for error)
        """
        try:
            self.logger.info("Starting Data Structures module execution")
            
            print(f"=== {self.name.upper()} ===")
            print(f"Description: {self.description}")
            print(f"Version: {self.version}")
            print()
            
            operation = getattr(args, 'operation', None)
            
            if operation == "reverse":
                return self._execute_reverse(args)
            elif operation == "sort":
                return self._execute_sort(args)
            elif operation == "merge":
                return self._execute_merge(args)
            elif operation == "demo":
                return self._execute_demo()
            else:
                print("Please specify an operation: reverse, sort, merge, or demo")
                return 1
            
        except Exception as e:
            self.logger.error(f"Error in Data Structures execution: {str(e)}")
            raise ModuleError(self.name, str(e))
    
    def _execute_reverse(self, args: argparse.Namespace) -> int:
        """Execute reverse operation."""
        values = [int(x.strip()) for x in args.values.split(',')]
        
        # Create linked list
        original_list = SinglyLinkedList()
        original_list.from_list(values)
        
        print(f"Original list: {original_list}")
        
        # Reverse the list
        reversed_list = reverse_linked_list(original_list)
        
        print(f"Reversed list: {reversed_list}")
        print(f"Original list (unchanged): {original_list}")
        
        return 0
    
    def _execute_sort(self, args: argparse.Namespace) -> int:
        """Execute sort operation."""
        values = [int(x.strip()) for x in args.values.split(',')]
        
        # Create linked list
        original_list = SinglyLinkedList()
        original_list.from_list(values)
        
        print(f"Original list: {original_list}")
        
        # Sort the list
        if args.algorithm == "insertion":
            sorted_list = insertion_sort_linked_list(original_list)
        
        print(f"Sorted list ({args.algorithm} sort): {sorted_list}")
        print(f"Original list (unchanged): {original_list}")
        
        return 0
    
    def _execute_merge(self, args: argparse.Namespace) -> int:
        """Execute merge operation."""
        list1_values = [int(x.strip()) for x in args.list1.split(',')]
        list2_values = [int(x.strip()) for x in args.list2.split(',')]
        
        # Create linked lists
        list1 = SinglyLinkedList()
        list1.from_list(list1_values)
        
        list2 = SinglyLinkedList()
        list2.from_list(list2_values)
        
        print(f"List 1: {list1}")
        print(f"List 2: {list2}")
        
        # Merge the lists
        merged_list = merge_sorted_linked_lists(list1, list2)
        
        print(f"Merged list: {merged_list}")
        print(f"List 1 (unchanged): {list1}")
        print(f"List 2 (unchanged): {list2}")
        
        return 0
    
    def _execute_demo(self) -> int:
        """Execute demo with example data."""
        print("=== DEMO: All Data Structures Operations ===\n")
        
        # Demo 1: Reverse
        print("1. REVERSE OPERATION")
        print("-" * 30)
        demo_list = SinglyLinkedList()
        demo_list.from_list([1, 2, 3, 4, 5])
        print(f"Original: {demo_list}")
        reversed_demo = reverse_linked_list(demo_list)
        print(f"Reversed: {reversed_demo}")
        print()
        
        # Demo 2: Sort
        print("2. SORT OPERATION")
        print("-" * 30)
        unsorted_list = SinglyLinkedList()
        unsorted_list.from_list([5, 2, 8, 1, 9, 3])
        print(f"Original: {unsorted_list}")
        sorted_demo = insertion_sort_linked_list(unsorted_list)
        print(f"Sorted: {sorted_demo}")
        print()
        
        # Demo 3: Merge
        print("3. MERGE OPERATION")
        print("-" * 30)
        list_a = SinglyLinkedList()
        list_a.from_list([1, 3, 5, 7])
        list_b = SinglyLinkedList()
        list_b.from_list([2, 4, 6, 8])
        print(f"List A: {list_a}")
        print(f"List B: {list_b}")
        merged_demo = merge_sorted_linked_lists(list_a, list_b)
        print(f"Merged: {merged_demo}")
        print()
        
        print("All operations completed successfully!")
        return 0


def main():
    """Main entry point for Data Structures Module."""
    module = DataStructuresModule()
    return module.run()


if __name__ == "__main__":
    exit(main())