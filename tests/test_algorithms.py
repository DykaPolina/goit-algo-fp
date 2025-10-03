"""
Tests for algorithms module functionality.
"""

import pytest
from unittest.mock import Mock, patch
from cli_app.modules.algorithms import (
    FoodItem, Solution, FoodSelectionAlgorithms, AlgorithmsModule
)


class TestFoodItem:
    """Test FoodItem class."""
    
    def test_food_item_creation(self):
        """Test food item creation."""
        item = FoodItem("pizza", 50.0, 300)
        assert item.name == "pizza"
        assert item.cost == 50.0
        assert item.calories == 300
    
    def test_calorie_cost_ratio(self):
        """Test calorie-to-cost ratio calculation."""
        item = FoodItem("pizza", 50.0, 300)
        assert item.calorie_cost_ratio == 6.0  # 300/50 = 6
        
        item2 = FoodItem("pepsi", 10.0, 100)
        assert item2.calorie_cost_ratio == 10.0  # 100/10 = 10
    
    def test_calorie_cost_ratio_zero_cost(self):
        """Test calorie-to-cost ratio with zero cost."""
        item = FoodItem("free_food", 0.0, 100)
        assert item.calorie_cost_ratio == 0.0


class TestSolution:
    """Test Solution class."""
    
    def test_solution_creation(self):
        """Test solution creation."""
        solution = Solution(
            selected_items=["pizza", "pepsi"],
            total_cost=60.0,
            total_calories=400,
            algorithm_type="Greedy"
        )
        assert solution.selected_items == ["pizza", "pepsi"]
        assert solution.total_cost == 60.0
        assert solution.total_calories == 400
        assert solution.algorithm_type == "Greedy"
    
    def test_solution_string_representation(self):
        """Test solution string representation."""
        solution = Solution(
            selected_items=["pizza"],
            total_cost=50.0,
            total_calories=300,
            algorithm_type="Test"
        )
        solution_str = str(solution)
        assert "Test Solution:" in solution_str
        assert "pizza" in solution_str
        assert "50.0" in solution_str
        assert "300" in solution_str


class TestFoodSelectionAlgorithms:
    """Test FoodSelectionAlgorithms class."""
    
    def test_initialization(self):
        """Test algorithm initialization."""
        items = {
            "pizza": {"cost": 50, "calories": 300},
            "pepsi": {"cost": 10, "calories": 100}
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        assert len(algorithms.food_items) == 2
        assert algorithms.food_items[0].name in ["pizza", "pepsi"]
        assert algorithms.food_items[1].name in ["pizza", "pepsi"]
    
    def test_greedy_algorithm_simple(self):
        """Test greedy algorithm with simple case."""
        items = {
            "pepsi": {"cost": 10, "calories": 100},  # Ratio: 10
            "pizza": {"cost": 50, "calories": 300}   # Ratio: 6
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        solution = algorithms.greedy_algorithm(60.0)
        
        # Should select pepsi first (higher ratio), then pizza
        assert "pepsi" in solution.selected_items
        assert "pizza" in solution.selected_items
        assert solution.total_cost == 60.0
        assert solution.total_calories == 400
        assert solution.algorithm_type == "Greedy"
    
    def test_greedy_algorithm_budget_constraint(self):
        """Test greedy algorithm with budget constraint."""
        items = {
            "pepsi": {"cost": 10, "calories": 100},
            "pizza": {"cost": 50, "calories": 300}
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        solution = algorithms.greedy_algorithm(30.0)
        
        # Should only select pepsi (pizza doesn't fit in budget)
        assert "pepsi" in solution.selected_items
        assert "pizza" not in solution.selected_items
        assert solution.total_cost == 10.0
        assert solution.total_calories == 100
    
    def test_dynamic_programming_simple(self):
        """Test dynamic programming algorithm with simple case."""
        items = {
            "pepsi": {"cost": 10, "calories": 100},
            "pizza": {"cost": 50, "calories": 300}
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        solution = algorithms.dynamic_programming(60.0)
        
        # Should select both items (optimal solution)
        assert "pepsi" in solution.selected_items
        assert "pizza" in solution.selected_items
        assert solution.total_cost == 60.0
        assert solution.total_calories == 400
        assert solution.algorithm_type == "Dynamic Programming"
    
    def test_dynamic_programming_budget_constraint(self):
        """Test dynamic programming with budget constraint."""
        items = {
            "pepsi": {"cost": 10, "calories": 100},
            "pizza": {"cost": 50, "calories": 300}
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        solution = algorithms.dynamic_programming(30.0)
        
        # Should select pepsi (optimal for this budget)
        assert "pepsi" in solution.selected_items
        assert "pizza" not in solution.selected_items
        assert solution.total_cost == 10.0
        assert solution.total_calories == 100
    
    def test_dynamic_programming_complex_case(self):
        """Test dynamic programming with more complex case."""
        items = {
            "item1": {"cost": 10, "calories": 60},   # Ratio: 6
            "item2": {"cost": 20, "calories": 100},  # Ratio: 5
            "item3": {"cost": 30, "calories": 120}   # Ratio: 4
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        solution = algorithms.dynamic_programming(30.0)
        
        # Should select item1 + item2 (60 + 100 = 160 calories)
        # Not item3 alone (120 calories)
        assert solution.total_calories == 160
        assert solution.total_cost == 30.0
    
    def test_compare_algorithms(self):
        """Test algorithm comparison."""
        items = {
            "pepsi": {"cost": 10, "calories": 100},
            "pizza": {"cost": 50, "calories": 300}
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        comparison = algorithms.compare_algorithms(60.0)
        
        assert comparison['budget'] == 60.0
        assert 'greedy' in comparison
        assert 'dynamic_programming' in comparison
        assert 'calorie_difference' in comparison
        assert 'cost_difference' in comparison
        assert 'dp_better' in comparison
        
        # Both should find the same solution in this case
        assert comparison['greedy'].total_calories == comparison['dynamic_programming'].total_calories
    
    def test_get_food_info(self):
        """Test getting food information."""
        items = {
            "pepsi": {"cost": 10, "calories": 100},
            "pizza": {"cost": 50, "calories": 300}
        }
        algorithms = FoodSelectionAlgorithms(items)
        
        info = algorithms.get_food_info()
        
        assert info['total_items'] == 2
        assert len(info['items']) == 2
        
        # Items should be sorted by ratio (pepsi first)
        assert info['items'][0]['name'] == "pepsi"
        assert info['items'][0]['calorie_cost_ratio'] == 10.0
        assert info['items'][1]['name'] == "pizza"
        assert info['items'][1]['calorie_cost_ratio'] == 6.0


class TestAlgorithmsModule:
    """Test AlgorithmsModule class."""
    
    def test_module_initialization(self):
        """Test module initialization."""
        module = AlgorithmsModule()
        assert module.name == "algorithms"
        assert "greedy" in module.description.lower()
        assert module.version == "1.0.0"
    
    def test_module_argument_parser(self):
        """Test module argument parser creation."""
        module = AlgorithmsModule()
        parser = module.get_argument_parser()
        
        # Test that subparsers are created
        assert hasattr(parser, '_subparsers')
    
    def test_get_default_items(self):
        """Test getting default food items."""
        module = AlgorithmsModule()
        items = module._get_default_items()
        
        assert isinstance(items, dict)
        assert len(items) == 6
        assert "pizza" in items
        assert "pepsi" in items
        assert "hamburger" in items
        
        # Check structure
        for name, data in items.items():
            assert 'cost' in data
            assert 'calories' in data
            assert isinstance(data['cost'], (int, float))
            assert isinstance(data['calories'], int)
    
    def test_parse_custom_items_valid(self):
        """Test parsing valid custom items."""
        module = AlgorithmsModule()
        items_str = '{"pizza": {"cost": 50, "calories": 300}, "pepsi": {"cost": 10, "calories": 100}}'
        
        items = module._parse_custom_items(items_str)
        
        assert isinstance(items, dict)
        assert "pizza" in items
        assert "pepsi" in items
        assert items["pizza"]["cost"] == 50
        assert items["pizza"]["calories"] == 300
    
    def test_parse_custom_items_invalid(self):
        """Test parsing invalid custom items."""
        module = AlgorithmsModule()
        items_str = '{"pizza": {"cost": 50, "calories": 300}'  # Invalid JSON
        
        with pytest.raises(Exception):  # Should raise JSON decode error
            module._parse_custom_items(items_str)
    
    def test_validate_arguments_valid(self):
        """Test argument validation with valid input."""
        module = AlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.budget = 100.0
                self.items = '{"pizza": {"cost": 50, "calories": 300}}'
        
        args = MockArgs()
        # Should not raise any exception
        module.validate_arguments(args)
    
    def test_validate_arguments_invalid_budget(self):
        """Test argument validation with invalid budget."""
        module = AlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.budget = -10.0  # Invalid
        
        args = MockArgs()
        with pytest.raises(ValueError, match="Budget must be positive"):
            module.validate_arguments(args)
    
    def test_validate_arguments_invalid_items(self):
        """Test argument validation with invalid items."""
        module = AlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.items = '{"pizza": {"cost": 50, "calories": 300}'  # Invalid JSON
        
        args = MockArgs()
        with pytest.raises(ValueError, match="Items must be valid JSON format"):
            module.validate_arguments(args)
    
    @patch('cli_app.modules.algorithms.FoodSelectionAlgorithms')
    def test_execute_greedy(self, mock_algorithms_class):
        """Test greedy algorithm execution."""
        # Mock the algorithms instance
        mock_algorithms = Mock()
        mock_solution = Mock()
        mock_solution.selected_items = ["pizza"]
        mock_solution.total_cost = 50.0
        mock_solution.total_calories = 300
        mock_solution.algorithm_type = "Greedy"
        mock_algorithms.greedy_algorithm.return_value = mock_solution
        mock_algorithms_class.return_value = mock_algorithms
        
        module = AlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "greedy"
                self.budget = 100.0
                self.items = None
        
        args = MockArgs()
        result = module._execute_greedy(args)
        
        assert result == 0
        mock_algorithms_class.assert_called_once()
        mock_algorithms.greedy_algorithm.assert_called_once_with(100.0)
    
    @patch('cli_app.modules.algorithms.FoodSelectionAlgorithms')
    def test_execute_dynamic(self, mock_algorithms_class):
        """Test dynamic programming execution."""
        # Mock the algorithms instance
        mock_algorithms = Mock()
        mock_solution = Mock()
        mock_solution.selected_items = ["pizza"]
        mock_solution.total_cost = 50.0
        mock_solution.total_calories = 300
        mock_solution.algorithm_type = "Dynamic Programming"
        mock_algorithms.dynamic_programming.return_value = mock_solution
        mock_algorithms_class.return_value = mock_algorithms
        
        module = AlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "dynamic"
                self.budget = 100.0
                self.items = None
        
        args = MockArgs()
        result = module._execute_dynamic(args)
        
        assert result == 0
        mock_algorithms_class.assert_called_once()
        mock_algorithms.dynamic_programming.assert_called_once_with(100.0)
    
    def test_execute_invalid_operation(self):
        """Test execution with invalid operation."""
        module = AlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "invalid"
        
        args = MockArgs()
        result = module.execute(args)
        
        assert result == 1  # Should return error code
