"""
Algorithms Module - Greedy Algorithms and Dynamic Programming
Implements greedy and dynamic programming algorithms for food selection optimization.
"""

import argparse
from typing import Dict, List, Any
from dataclasses import dataclass

from ..core.base_module import BaseModule
from ..core.exceptions import ModuleError


@dataclass
class FoodItem:
    """Represents a food item with cost and calorie information."""
    name: str
    cost: float
    calories: int
    
    @property
    def calorie_cost_ratio(self) -> float:
        """Calculate the ratio of calories to cost."""
        return self.calories / self.cost if self.cost > 0 else 0.0


@dataclass
class Solution:
    """Represents a solution to the food selection problem."""
    selected_items: List[str]
    total_cost: float
    total_calories: int
    algorithm_type: str
    
    def __str__(self) -> str:
        return (f"{self.algorithm_type} Solution:\n"
                f"  Selected items: {', '.join(self.selected_items)}\n"
                f"  Total cost: {self.total_cost}\n"
                f"  Total calories: {self.total_calories}")


class FoodSelectionAlgorithms:
    """
    Implementation of greedy and dynamic programming algorithms
    for food selection optimization.
    """
    
    def __init__(self, items: Dict[str, Dict[str, Any]]):
        """
        Initialize with food items.
        
        Args:
            items: Dictionary of food items with cost and calories
        """
        self.items = items
        self.food_items = self._convert_to_food_items()
    
    def _convert_to_food_items(self) -> List[FoodItem]:
        """Convert items dictionary to FoodItem objects."""
        food_items = []
        for name, data in self.items.items():
            food_item = FoodItem(
                name=name,
                cost=float(data['cost']),
                calories=int(data['calories'])
            )
            food_items.append(food_item)
        return food_items
    
    def greedy_algorithm(self, budget: float) -> Solution:
        """
        Greedy algorithm that selects dishes by maximizing the ratio of calories to cost
        without exceeding the given budget.
        
        Args:
            budget: Maximum budget constraint
            
        Returns:
            Solution object with selected items and totals
        """
        # Sort items by calorie-to-cost ratio (descending)
        sorted_items = sorted(self.food_items, 
                            key=lambda x: x.calorie_cost_ratio, 
                            reverse=True)
        
        selected_items = []
        total_cost = 0.0
        total_calories = 0
        
        # Greedily select items with highest calorie-to-cost ratio
        for item in sorted_items:
            if total_cost + item.cost <= budget:
                selected_items.append(item.name)
                total_cost += item.cost
                total_calories += item.calories
        
        return Solution(
            selected_items=selected_items,
            total_cost=total_cost,
            total_calories=total_calories,
            algorithm_type="Greedy"
        )
    
    def dynamic_programming(self, budget: float) -> Solution:
        """
        Dynamic programming algorithm that calculates the optimal set of dishes
        to maximize calories within a given budget.
        
        Args:
            budget: Maximum budget constraint
            
        Returns:
            Solution object with selected items and totals
        """
        # Convert budget to integer for DP table (assuming costs are integers or can be rounded)
        budget_int = int(budget)
        
        # Create DP table: dp[i][w] = maximum calories achievable with first i items and budget w
        n = len(self.food_items)
        dp = [[0 for _ in range(budget_int + 1)] for _ in range(n + 1)]
        
        # Fill the DP table
        for i in range(1, n + 1):
            item = self.food_items[i - 1]
            item_cost = int(item.cost)
            
            for w in range(budget_int + 1):
                # Don't include the item
                dp[i][w] = dp[i - 1][w]
                
                # Include the item if it fits in the budget
                if item_cost <= w:
                    dp[i][w] = max(dp[i][w], 
                                 dp[i - 1][w - item_cost] + item.calories)
        
        # Backtrack to find the selected items
        selected_items = []
        total_cost = 0.0
        total_calories = dp[n][budget_int]
        
        w = budget_int
        for i in range(n, 0, -1):
            item = self.food_items[i - 1]
            item_cost = int(item.cost)
            
            # Check if this item was included
            if w >= item_cost and dp[i][w] == dp[i - 1][w - item_cost] + item.calories:
                selected_items.append(item.name)
                total_cost += item.cost
                w -= item_cost
        
        selected_items.reverse()  # Reverse to get correct order
        
        return Solution(
            selected_items=selected_items,
            total_cost=total_cost,
            total_calories=total_calories,
            algorithm_type="Dynamic Programming"
        )
    
    def compare_algorithms(self, budget: float) -> Dict[str, Any]:
        """
        Compare greedy and dynamic programming solutions.
        
        Args:
            budget: Maximum budget constraint
            
        Returns:
            Dictionary with comparison results
        """
        greedy_solution = self.greedy_algorithm(budget)
        dp_solution = self.dynamic_programming(budget)
        
        return {
            'budget': budget,
            'greedy': greedy_solution,
            'dynamic_programming': dp_solution,
            'calorie_difference': dp_solution.total_calories - greedy_solution.total_calories,
            'cost_difference': dp_solution.total_cost - greedy_solution.total_cost,
            'dp_better': dp_solution.total_calories > greedy_solution.total_calories
        }
    
    def get_food_info(self) -> Dict[str, Any]:
        """
        Get information about all available food items.
        
        Returns:
            Dictionary with food items information
        """
        info = {
            'total_items': len(self.food_items),
            'items': []
        }
        
        for item in sorted(self.food_items, key=lambda x: x.calorie_cost_ratio, reverse=True):
            info['items'].append({
                'name': item.name,
                'cost': item.cost,
                'calories': item.calories,
                'calorie_cost_ratio': round(item.calorie_cost_ratio, 2)
            })
        
        return info


class AlgorithmsModule(BaseModule):
    """Algorithms Module implementation for greedy and dynamic programming."""

    @property
    def name(self) -> str:
        return "algorithms"

    @property
    def description(self) -> str:
        return "Greedy algorithms and dynamic programming for food selection optimization"

    @property
    def version(self) -> str:
        return "1.0.0"

    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        subparsers = parser.add_subparsers(dest="operation", help="Available operations")
        
        # Greedy algorithm operation
        greedy_parser = subparsers.add_parser("greedy", help="Run greedy algorithm")
        greedy_parser.add_argument("--budget", type=float, required=True,
                                  help="Budget constraint for food selection")
        greedy_parser.add_argument("--items", type=str, required=False,
                                  help="Custom food items as JSON string (optional)")
        
        # Dynamic programming operation
        dp_parser = subparsers.add_parser("dynamic", help="Run dynamic programming algorithm")
        dp_parser.add_argument("--budget", type=float, required=True,
                              help="Budget constraint for food selection")
        dp_parser.add_argument("--items", type=str, required=False,
                              help="Custom food items as JSON string (optional)")
        
        # Compare algorithms operation
        compare_parser = subparsers.add_parser("compare", help="Compare greedy and dynamic programming")
        compare_parser.add_argument("--budget", type=float, required=True,
                                   help="Budget constraint for food selection")
        compare_parser.add_argument("--items", type=str, required=False,
                                   help="Custom food items as JSON string (optional)")
        
        # Food info operation
        info_parser = subparsers.add_parser("info", help="Show food items information")
        info_parser.add_argument("--items", type=str, required=False,
                                help="Custom food items as JSON string (optional)")
        
        # Demo operation
        demo_parser = subparsers.add_parser("demo", help="Run demo with example budgets")

    def validate_arguments(self, args: argparse.Namespace) -> None:
        if hasattr(args, 'budget') and args.budget:
            if args.budget <= 0:
                raise ValueError("Budget must be positive")
        
        if hasattr(args, 'items') and args.items:
            try:
                import json
                json.loads(args.items)
            except json.JSONDecodeError:
                raise ValueError("Items must be valid JSON format")

    def _get_default_items(self) -> Dict[str, Dict[str, Any]]:
        """Get default food items."""
        return {
            "pizza": {"cost": 50, "calories": 300},
            "hamburger": {"cost": 40, "calories": 250},
            "hot-dog": {"cost": 30, "calories": 200},
            "pepsi": {"cost": 10, "calories": 100},
            "cola": {"cost": 15, "calories": 220},
            "potato": {"cost": 25, "calories": 350}
        }

    def _parse_custom_items(self, items_str: str) -> Dict[str, Dict[str, Any]]:
        """Parse custom items from JSON string."""
        import json
        return json.loads(items_str)

    def execute(self, args: argparse.Namespace) -> int:
        try:
            self.logger.info("Starting Algorithms module execution")
            print(f"=== {self.name.upper()} ===")
            print(f"Description: {self.description}")
            print(f"Version: {self.version}\n")
            
            operation = getattr(args, 'operation', None)
            
            if operation == "greedy":
                return self._execute_greedy(args)
            elif operation == "dynamic":
                return self._execute_dynamic(args)
            elif operation == "compare":
                return self._execute_compare(args)
            elif operation == "info":
                return self._execute_info(args)
            elif operation == "demo":
                return self._execute_demo()
            else:
                print("Please specify an operation: greedy, dynamic, compare, info, or demo")
                return 1
                
        except Exception as e:
            self.logger.error(f"Error in Algorithms execution: {str(e)}")
            raise ModuleError(self.name, str(e))

    def _execute_greedy(self, args: argparse.Namespace) -> int:
        """Execute greedy algorithm."""
        # Get items
        if args.items:
            try:
                items = self._parse_custom_items(args.items)
                print("Using custom food items")
            except Exception as e:
                print(f"❌ Error parsing custom items: {e}")
                return 1
        else:
            items = self._get_default_items()
            print("Using default food items")
        
        # Create algorithm instance
        algorithms = FoodSelectionAlgorithms(items)
        
        # Run greedy algorithm
        print(f"Running Greedy Algorithm with budget: {args.budget}")
        print("-" * 50)
        
        solution = algorithms.greedy_algorithm(args.budget)
        print(solution)
        
        return 0

    def _execute_dynamic(self, args: argparse.Namespace) -> int:
        """Execute dynamic programming algorithm."""
        # Get items
        if args.items:
            try:
                items = self._parse_custom_items(args.items)
                print("Using custom food items")
            except Exception as e:
                print(f"❌ Error parsing custom items: {e}")
                return 1
        else:
            items = self._get_default_items()
            print("Using default food items")
        
        # Create algorithm instance
        algorithms = FoodSelectionAlgorithms(items)
        
        # Run dynamic programming algorithm
        print(f"Running Dynamic Programming Algorithm with budget: {args.budget}")
        print("-" * 50)
        
        solution = algorithms.dynamic_programming(args.budget)
        print(solution)
        
        return 0

    def _execute_compare(self, args: argparse.Namespace) -> int:
        """Execute comparison of both algorithms."""
        # Get items
        if args.items:
            try:
                items = self._parse_custom_items(args.items)
                print("Using custom food items")
            except Exception as e:
                print(f"❌ Error parsing custom items: {e}")
                return 1
        else:
            items = self._get_default_items()
            print("Using default food items")
        
        # Create algorithm instance
        algorithms = FoodSelectionAlgorithms(items)
        
        # Compare algorithms
        print(f"Comparing Algorithms with budget: {args.budget}")
        print("=" * 60)
        
        comparison = algorithms.compare_algorithms(args.budget)
        
        print("GREEDY ALGORITHM:")
        print(comparison['greedy'])
        print()
        
        print("DYNAMIC PROGRAMMING ALGORITHM:")
        print(comparison['dynamic_programming'])
        print()
        
        print("COMPARISON:")
        print(f"  Calorie difference: {comparison['calorie_difference']} calories")
        print(f"  Cost difference: {comparison['cost_difference']}")
        print(f"  Dynamic Programming better: {comparison['dp_better']}")
        
        return 0

    def _execute_info(self, args: argparse.Namespace) -> int:
        """Execute food items information display."""
        # Get items
        if args.items:
            try:
                items = self._parse_custom_items(args.items)
                print("Custom food items:")
            except Exception as e:
                print(f"❌ Error parsing custom items: {e}")
                return 1
        else:
            items = self._get_default_items()
            print("Default food items:")
        
        # Create algorithm instance and get info
        algorithms = FoodSelectionAlgorithms(items)
        info = algorithms.get_food_info()
        
        print(f"Total items: {info['total_items']}")
        print("\nItems sorted by calorie-to-cost ratio (best first):")
        print("-" * 60)
        
        for item in info['items']:
            print(f"  {item['name']:12} | Cost: {item['cost']:6.1f} | "
                  f"Calories: {item['calories']:4} | Ratio: {item['calorie_cost_ratio']:6.2f}")
        
        return 0

    def _execute_demo(self) -> int:
        """Execute demo with example budgets."""
        print("=== DEMO: Greedy vs Dynamic Programming ===\n")
        
        # Get default items
        items = self._get_default_items()
        algorithms = FoodSelectionAlgorithms(items)
        
        # Demo with different budgets
        budgets = [50, 100, 150, 200]
        
        for budget in budgets:
            print(f"Budget: {budget}")
            print("-" * 40)
            
            comparison = algorithms.compare_algorithms(budget)
            
            print(f"Greedy: {comparison['greedy'].total_calories} calories "
                  f"({', '.join(comparison['greedy'].selected_items)})")
            print(f"Dynamic: {comparison['dynamic_programming'].total_calories} calories "
                  f"({', '.join(comparison['dynamic_programming'].selected_items)})")
            
            if comparison['dp_better']:
                print(f"✅ Dynamic Programming is better by {comparison['calorie_difference']} calories")
            else:
                print("✅ Both algorithms found the same solution")
            
            print()
        
        print("All demo comparisons completed successfully!")
        return 0


def main():
    """Main entry point for Algorithms Module."""
    module = AlgorithmsModule()
    return module.run()


if __name__ == "__main__":
    exit(main())