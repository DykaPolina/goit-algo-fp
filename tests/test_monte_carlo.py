"""
Tests for Monte Carlo module functionality.
"""

import pytest
from unittest.mock import Mock, patch
from cli_app.modules.monte_carlo import (
    DiceResult, MonteCarloDiceSimulation, MonteCarloModule
)


class TestDiceResult:
    """Test DiceResult class."""
    
    def test_dice_result_creation(self):
        """Test dice result creation."""
        result = DiceResult(
            sum_value=7,
            count=1000,
            probability=16.67,
            theoretical_probability=16.67,
            difference=0.0
        )
        assert result.sum_value == 7
        assert result.count == 1000
        assert result.probability == 16.67
        assert result.theoretical_probability == 16.67
        assert result.difference == 0.0
    
    def test_dice_result_string_representation(self):
        """Test dice result string representation."""
        result = DiceResult(
            sum_value=7,
            count=1000,
            probability=16.67,
            theoretical_probability=16.67,
            difference=0.0
        )
        result_str = str(result)
        assert "Sum  7:" in result_str
        assert "1000 times" in result_str
        assert "16.67%" in result_str


class TestMonteCarloDiceSimulation:
    """Test MonteCarloDiceSimulation class."""
    
    def test_simulation_initialization(self):
        """Test simulation initialization."""
        simulation = MonteCarloDiceSimulation()
        assert simulation.total_rolls == 0
        assert len(simulation.results) == 0
        assert len(simulation.theoretical_probabilities) == 11  # Sums 2-12
    
    def test_theoretical_probabilities(self):
        """Test theoretical probability calculations."""
        simulation = MonteCarloDiceSimulation()
        theoretical = simulation.theoretical_probabilities
        
        # Test key probabilities
        assert theoretical[2] == pytest.approx(2.78, abs=0.01)   # 1/36
        assert theoretical[7] == pytest.approx(16.67, abs=0.01)  # 6/36
        assert theoretical[12] == pytest.approx(2.78, abs=0.01)  # 1/36
        
        # Test symmetry
        assert theoretical[2] == theoretical[12]
        assert theoretical[3] == theoretical[11]
        assert theoretical[4] == theoretical[10]
        assert theoretical[5] == theoretical[9]
        assert theoretical[6] == theoretical[8]
    
    def test_roll_dice(self):
        """Test dice rolling."""
        simulation = MonteCarloDiceSimulation()
        
        # Test multiple rolls
        for _ in range(100):
            sum_value = simulation.roll_dice()
            assert 2 <= sum_value <= 12
        
        # Test that all possible sums can occur
        sums = set()
        for _ in range(1000):
            sums.add(simulation.roll_dice())
        
        # Should get most sums in 1000 rolls
        assert len(sums) >= 8  # Should get at least 8 different sums
    
    def test_simulate_rolls(self):
        """Test dice roll simulation."""
        simulation = MonteCarloDiceSimulation()
        
        results = simulation.simulate_rolls(1000)
        
        assert simulation.total_rolls == 1000
        assert len(results) > 0
        
        # Check that all results are valid sums
        for sum_value in results.keys():
            assert 2 <= sum_value <= 12
        
        # Check that total count matches number of rolls
        total_count = sum(results.values())
        assert total_count == 1000
    
    def test_calculate_probabilities(self):
        """Test probability calculation."""
        simulation = MonteCarloDiceSimulation()
        
        # Simulate some rolls
        simulation.simulate_rolls(1000)
        results = simulation.calculate_probabilities()
        
        assert len(results) == 11  # Sums 2-12
        
        # Check that all results have correct structure
        for result in results:
            assert 2 <= result.sum_value <= 12
            assert result.count >= 0
            assert 0 <= result.probability <= 100
            assert 0 <= result.theoretical_probability <= 100
            assert isinstance(result.difference, float)
    
    def test_create_probability_table(self):
        """Test probability table creation."""
        simulation = MonteCarloDiceSimulation()
        simulation.simulate_rolls(1000)
        results = simulation.calculate_probabilities()
        
        table = simulation.create_probability_table(results)
        
        assert "Monte Carlo Dice Simulation Results" in table
        assert "Sum" in table
        assert "Count" in table
        assert "Monte Carlo" in table
        assert "Theoretical" in table
        assert "Difference" in table
        assert "1,000" in table  # Total rolls (with comma formatting)
    
    def test_analyze_accuracy(self):
        """Test accuracy analysis."""
        simulation = MonteCarloDiceSimulation()
        simulation.simulate_rolls(10000)
        results = simulation.calculate_probabilities()
        
        analysis = simulation.analyze_accuracy(results)
        
        assert 'max_difference' in analysis
        assert 'average_difference' in analysis
        assert 'rmse' in analysis
        assert 'worst_sum' in analysis
        assert 'worst_difference' in analysis
        assert 'total_rolls' in analysis
        assert 'accuracy_percentage' in analysis
        
        assert analysis['total_rolls'] == 10000
        assert analysis['max_difference'] >= 0
        assert analysis['average_difference'] >= 0
        assert analysis['accuracy_percentage'] <= 100
        assert 2 <= analysis['worst_sum'] <= 12
    
    @patch('matplotlib.pyplot.figure')
    @patch('matplotlib.pyplot.bar')
    @patch('matplotlib.pyplot.xlabel')
    @patch('matplotlib.pyplot.ylabel')
    @patch('matplotlib.pyplot.title')
    @patch('matplotlib.pyplot.legend')
    @patch('matplotlib.pyplot.grid')
    @patch('matplotlib.pyplot.text')
    @patch('matplotlib.pyplot.tight_layout')
    @patch('matplotlib.pyplot.savefig')
    @patch('matplotlib.pyplot.close')
    def test_create_probability_graph(self, mock_close, mock_savefig, mock_tight_layout,
                                     mock_text, mock_grid, mock_legend, mock_title,
                                     mock_ylabel, mock_xlabel, mock_bar, mock_figure):
        """Test probability graph creation."""
        simulation = MonteCarloDiceSimulation()
        simulation.simulate_rolls(1000)
        results = simulation.calculate_probabilities()
        
        with patch('tempfile.NamedTemporaryFile') as mock_temp:
            mock_temp.return_value.__enter__.return_value.name = "test.png"
            simulation.create_probability_graph(results, "test.png")
            
            # Check that matplotlib functions were called
            assert mock_figure.call_count >= 1  # May be called multiple times
            mock_bar.assert_called()
            mock_xlabel.assert_called_once()
            mock_ylabel.assert_called_once()
            mock_title.assert_called_once()
            mock_legend.assert_called_once()
            mock_grid.assert_called_once()
            mock_tight_layout.assert_called_once()
            mock_savefig.assert_called_once()
            mock_close.assert_called_once()
    
    def test_run_convergence_analysis(self):
        """Test convergence analysis."""
        simulation = MonteCarloDiceSimulation()
        
        convergence_data = simulation.run_convergence_analysis(1000, 500)
        
        assert len(convergence_data) == 2  # 500 and 1000 rolls
        
        for data in convergence_data:
            assert 'rolls' in data
            assert 'avg_difference' in data
            assert 'rmse' in data
            assert 'accuracy' in data
            assert data['rolls'] in [500, 1000]
            assert data['avg_difference'] >= 0
            assert data['accuracy'] <= 100


class TestMonteCarloModule:
    """Test MonteCarloModule class."""
    
    def test_module_initialization(self):
        """Test module initialization."""
        module = MonteCarloModule()
        assert module.name == "monte-carlo"
        assert "monte carlo" in module.description.lower()
        assert module.version == "1.0.0"
    
    def test_module_argument_parser(self):
        """Test module argument parser creation."""
        module = MonteCarloModule()
        parser = module.get_argument_parser()
        
        # Test that subparsers are created
        assert hasattr(parser, '_subparsers')
    
    def test_validate_arguments_valid(self):
        """Test argument validation with valid input."""
        module = MonteCarloModule()
        
        class MockArgs:
            def __init__(self):
                self.rolls = 10000
                self.max_rolls = 100000
                self.step_size = 10000
        
        args = MockArgs()
        # Should not raise any exception
        module.validate_arguments(args)
    
    def test_validate_arguments_invalid_rolls(self):
        """Test argument validation with invalid rolls."""
        module = MonteCarloModule()
        
        class MockArgs:
            def __init__(self):
                self.rolls = 50  # Too few
        
        args = MockArgs()
        with pytest.raises(ValueError, match="Number of rolls must be at least 100"):
            module.validate_arguments(args)
    
    def test_validate_arguments_invalid_max_rolls(self):
        """Test argument validation with invalid max rolls."""
        module = MonteCarloModule()
        
        class MockArgs:
            def __init__(self):
                self.max_rolls = 500  # Too few
        
        args = MockArgs()
        with pytest.raises(ValueError, match="Maximum rolls must be at least 1000"):
            module.validate_arguments(args)
    
    @patch('cli_app.modules.monte_carlo.MonteCarloDiceSimulation')
    def test_execute_simulate(self, mock_simulation_class):
        """Test simulate operation."""
        # Mock the simulation instance
        mock_simulation = Mock()
        mock_simulation.simulate_rolls.return_value = {7: 1000}
        mock_simulation.calculate_probabilities.return_value = []
        mock_simulation.create_probability_table.return_value = "Test table"
        mock_simulation.analyze_accuracy.return_value = {
            'average_difference': 0.5,
            'max_difference': 1.0,
            'rmse': 0.3,
            'accuracy_percentage': 99.5,
            'worst_sum': 2,
            'worst_difference': 1.0
        }
        mock_simulation_class.return_value = mock_simulation
        
        module = MonteCarloModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "simulate"
                self.rolls = 10000
                self.output = None
                self.table_only = False
        
        args = MockArgs()
        result = module._execute_simulate(args)
        
        assert result == 0
        mock_simulation_class.assert_called_once()
        mock_simulation.simulate_rolls.assert_called_once_with(10000)
        mock_simulation.calculate_probabilities.assert_called_once()
        mock_simulation.create_probability_table.assert_called_once()
        mock_simulation.analyze_accuracy.assert_called_once()
    
    def test_execute_theoretical(self):
        """Test theoretical operation."""
        module = MonteCarloModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "theoretical"
        
        args = MockArgs()
        result = module._execute_theoretical()
        
        assert result == 0  # Should complete successfully
    
    def test_execute_invalid_operation(self):
        """Test execution with invalid operation."""
        module = MonteCarloModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "invalid"
        
        args = MockArgs()
        result = module.execute(args)
        
        assert result == 1  # Should return error code
