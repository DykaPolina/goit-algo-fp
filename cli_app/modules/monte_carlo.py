"""
Monte Carlo Module - Dice Rolling Simulation
Implements Monte Carlo simulation for calculating dice sum probabilities.
"""

import argparse
import random
import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np

from ..core.base_module import BaseModule
from ..core.exceptions import ModuleError


@dataclass
class DiceResult:
    """Represents the result of a dice simulation."""
    sum_value: int
    count: int
    probability: float
    theoretical_probability: float
    difference: float
    
    def __str__(self) -> str:
        return (f"Sum {self.sum_value:2d}: {self.count:6d} times "
                f"({self.probability:6.2f}%) | "
                f"Theoretical: {self.theoretical_probability:6.2f}% | "
                f"Difference: {self.difference:6.2f}%")


class MonteCarloDiceSimulation:
    """
    Monte Carlo simulation for dice rolling to calculate sum probabilities.
    """
    
    def __init__(self):
        """Initialize the Monte Carlo simulation."""
        self.results: Dict[int, int] = defaultdict(int)
        self.total_rolls = 0
        self.theoretical_probabilities = self._calculate_theoretical_probabilities()
    
    def _calculate_theoretical_probabilities(self) -> Dict[int, float]:
        """
        Calculate theoretical probabilities for dice sums.
        
        Returns:
            Dictionary mapping sum to theoretical probability percentage
        """
        # Theoretical probabilities for two dice (sum 2-12)
        theoretical = {
            2: (1/36) * 100,   # 2.78%
            3: (2/36) * 100,   # 5.56%
            4: (3/36) * 100,   # 8.33%
            5: (4/36) * 100,   # 11.11%
            6: (5/36) * 100,   # 13.89%
            7: (6/36) * 100,   # 16.67%
            8: (5/36) * 100,   # 13.89%
            9: (4/36) * 100,   # 11.11%
            10: (3/36) * 100,  # 8.33%
            11: (2/36) * 100,  # 5.56%
            12: (1/36) * 100   # 2.78%
        }
        return theoretical
    
    def roll_dice(self) -> int:
        """
        Simulate rolling two dice and return the sum.
        
        Returns:
            Sum of two dice rolls
        """
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        return die1 + die2
    
    def simulate_rolls(self, num_rolls: int) -> Dict[int, int]:
        """
        Simulate a large number of dice rolls.
        
        Args:
            num_rolls: Number of dice rolls to simulate
            
        Returns:
            Dictionary mapping sum to count of occurrences
        """
        self.results = defaultdict(int)
        self.total_rolls = num_rolls
        
        print(f"Simulating {num_rolls:,} dice rolls...")
        start_time = time.time()
        
        for _ in range(num_rolls):
            sum_value = self.roll_dice()
            self.results[sum_value] += 1
        
        elapsed_time = time.time() - start_time
        print(f"Simulation completed in {elapsed_time:.2f} seconds")
        
        return dict(self.results)
    
    def calculate_probabilities(self) -> List[DiceResult]:
        """
        Calculate probabilities for each sum based on simulation results.
        
        Returns:
            List of DiceResult objects with probabilities and comparisons
        """
        results = []
        
        for sum_value in range(2, 13):  # Sums from 2 to 12
            count = self.results.get(sum_value, 0)
            probability = (count / self.total_rolls) * 100 if self.total_rolls > 0 else 0
            theoretical_prob = self.theoretical_probabilities[sum_value]
            difference = probability - theoretical_prob
            
            result = DiceResult(
                sum_value=sum_value,
                count=count,
                probability=probability,
                theoretical_probability=theoretical_prob,
                difference=difference
            )
            results.append(result)
        
        return results
    
    def create_probability_table(self, results: List[DiceResult]) -> str:
        """
        Create a formatted table of probabilities.
        
        Args:
            results: List of DiceResult objects
            
        Returns:
            Formatted table string
        """
        table = "Monte Carlo Dice Simulation Results\n"
        table += "=" * 80 + "\n"
        table += f"{'Sum':<4} {'Count':<8} {'Monte Carlo':<12} {'Theoretical':<12} {'Difference':<12}\n"
        table += "-" * 80 + "\n"
        
        for result in results:
            table += (f"{result.sum_value:<4} {result.count:<8} "
                     f"{result.probability:>8.2f}%   {result.theoretical_probability:>8.2f}%   "
                     f"{result.difference:>+8.2f}%\n")
        
        table += "-" * 80 + "\n"
        table += f"Total rolls: {self.total_rolls:,}\n"
        
        return table
    
    def create_probability_graph(self, results: List[DiceResult], 
                                output_path: Optional[str] = None) -> None:
        """
        Create a graph comparing Monte Carlo and theoretical probabilities.
        
        Args:
            results: List of DiceResult objects
            output_path: Optional path to save the graph
        """
        sums = [r.sum_value for r in results]
        monte_carlo_probs = [r.probability for r in results]
        theoretical_probs = [r.theoretical_probability for r in results]
        
        plt.figure(figsize=(12, 8))
        
        x = np.arange(len(sums))
        width = 0.35
        
        plt.bar(x - width/2, monte_carlo_probs, width, label='Monte Carlo', 
                color='skyblue', alpha=0.8)
        plt.bar(x + width/2, theoretical_probs, width, label='Theoretical', 
                color='lightcoral', alpha=0.8)
        
        plt.xlabel('Sum of Two Dice')
        plt.ylabel('Probability (%)')
        plt.title(f'Dice Sum Probabilities Comparison (Monte Carlo vs Theoretical)\n'
                 f'Based on {self.total_rolls:,} simulations')
        plt.xticks(x, sums)
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for i, (mc, th) in enumerate(zip(monte_carlo_probs, theoretical_probs)):
            plt.text(i - width/2, mc + 0.5, f'{mc:.1f}%', ha='center', va='bottom', fontsize=9)
            plt.text(i + width/2, th + 0.5, f'{th:.1f}%', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"Probability graph saved to: {output_path}")
        else:
            plt.show()
        
        plt.close()
    
    def analyze_accuracy(self, results: List[DiceResult]) -> Dict[str, Any]:
        """
        Analyze the accuracy of Monte Carlo simulation compared to theoretical values.
        
        Args:
            results: List of DiceResult objects
            
        Returns:
            Dictionary with accuracy analysis
        """
        differences = [abs(r.difference) for r in results]
        max_difference = max(differences)
        avg_difference = sum(differences) / len(differences)
        
        # Calculate root mean square error
        rmse = np.sqrt(sum(d**2 for d in differences) / len(differences))
        
        # Find sum with largest difference
        worst_sum = max(results, key=lambda x: abs(x.difference))
        
        return {
            'max_difference': max_difference,
            'average_difference': avg_difference,
            'rmse': rmse,
            'worst_sum': worst_sum.sum_value,
            'worst_difference': worst_sum.difference,
            'total_rolls': self.total_rolls,
            'accuracy_percentage': 100 - avg_difference
        }
    
    def run_convergence_analysis(self, max_rolls: int = 100000, 
                                step_size: int = 10000) -> List[Dict[str, Any]]:
        """
        Run convergence analysis to see how accuracy improves with more rolls.
        
        Args:
            max_rolls: Maximum number of rolls to test
            step_size: Step size for number of rolls
            
        Returns:
            List of convergence data points
        """
        convergence_data = []
        
        print(f"Running convergence analysis from {step_size:,} to {max_rolls:,} rolls...")
        
        for num_rolls in range(step_size, max_rolls + 1, step_size):
            # Run simulation
            self.simulate_rolls(num_rolls)
            results = self.calculate_probabilities()
            
            # Calculate accuracy
            analysis = self.analyze_accuracy(results)
            convergence_data.append({
                'rolls': num_rolls,
                'avg_difference': analysis['average_difference'],
                'rmse': analysis['rmse'],
                'accuracy': analysis['accuracy_percentage']
            })
            
            print(f"  {num_rolls:,} rolls: Avg difference = {analysis['average_difference']:.3f}%")
        
        return convergence_data


class MonteCarloModule(BaseModule):
    """Monte Carlo Module implementation for dice simulation."""
    
    @property
    def name(self) -> str:
        return "monte-carlo"
    
    @property
    def description(self) -> str:
        return "Monte Carlo simulation for dice rolling and probability calculation"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        subparsers = parser.add_subparsers(dest="operation", help="Available operations")
        
        # Simulation operation
        sim_parser = subparsers.add_parser("simulate", help="Run Monte Carlo simulation")
        sim_parser.add_argument("--rolls", type=int, default=10000,
                               help="Number of dice rolls to simulate (default: 10000)")
        sim_parser.add_argument("--output", type=str, required=False,
                               help="Output file path for the graph")
        sim_parser.add_argument("--table-only", action="store_true",
                               help="Show only table, no graph")
        
        # Convergence analysis operation
        conv_parser = subparsers.add_parser("convergence", help="Run convergence analysis")
        conv_parser.add_argument("--max-rolls", type=int, default=100000,
                                help="Maximum number of rolls for convergence analysis")
        conv_parser.add_argument("--step-size", type=int, default=10000,
                                help="Step size for convergence analysis")
        conv_parser.add_argument("--output", type=str, required=False,
                                help="Output file path for the convergence graph")
        
        # Theoretical comparison operation
        theory_parser = subparsers.add_parser("theoretical", help="Show theoretical probabilities")
        
        # Demo operation
        demo_parser = subparsers.add_parser("demo", help="Run demo with different simulation sizes")

    def validate_arguments(self, args: argparse.Namespace) -> None:
        if hasattr(args, 'rolls') and args.rolls:
            if args.rolls < 100:
                raise ValueError("Number of rolls must be at least 100")
            if args.rolls > 10000000:
                raise ValueError("Number of rolls should not exceed 10,000,000")
        
        if hasattr(args, 'max_rolls') and args.max_rolls:
            if args.max_rolls < 1000:
                raise ValueError("Maximum rolls must be at least 1000")
        
        if hasattr(args, 'step_size') and args.step_size:
            if args.step_size < 100:
                raise ValueError("Step size must be at least 100")
    
    def execute(self, args: argparse.Namespace) -> int:
        try:
            self.logger.info("Starting Monte Carlo module execution")
            print(f"=== {self.name.upper()} ===")
            print(f"Description: {self.description}")
            print(f"Version: {self.version}\n")
            
            operation = getattr(args, 'operation', None)
            
            if operation == "simulate":
                return self._execute_simulate(args)
            elif operation == "convergence":
                return self._execute_convergence(args)
            elif operation == "theoretical":
                return self._execute_theoretical()
            elif operation == "demo":
                return self._execute_demo()
            else:
                print("Please specify an operation: simulate, convergence, theoretical, or demo")
                return 1
                
        except Exception as e:
            self.logger.error(f"Error in Monte Carlo execution: {str(e)}")
            raise ModuleError(self.name, str(e))

    def _execute_simulate(self, args: argparse.Namespace) -> int:
        """Execute Monte Carlo simulation."""
        simulation = MonteCarloDiceSimulation()
        
        # Run simulation
        simulation.simulate_rolls(args.rolls)
        results = simulation.calculate_probabilities()
        
        # Display results
        print("\n" + simulation.create_probability_table(results))
        
        # Analyze accuracy
        analysis = simulation.analyze_accuracy(results)
        print(f"\nAccuracy Analysis:")
        print(f"  Average difference: {analysis['average_difference']:.3f}%")
        print(f"  Maximum difference: {analysis['max_difference']:.3f}%")
        print(f"  Root Mean Square Error: {analysis['rmse']:.3f}%")
        print(f"  Overall accuracy: {analysis['accuracy_percentage']:.2f}%")
        print(f"  Worst performing sum: {analysis['worst_sum']} "
              f"(difference: {analysis['worst_difference']:+.2f}%)")
        
        # Create graph if requested
        if not args.table_only:
            output_path = args.output or f"dice_simulation_{args.rolls}.png"
            simulation.create_probability_graph(results, output_path)
        
        return 0

    def _execute_convergence(self, args: argparse.Namespace) -> int:
        """Execute convergence analysis."""
        simulation = MonteCarloDiceSimulation()
        
        # Run convergence analysis
        convergence_data = simulation.run_convergence_analysis(
            args.max_rolls, args.step_size
        )
        
        # Create convergence graph
        rolls = [d['rolls'] for d in convergence_data]
        avg_differences = [d['avg_difference'] for d in convergence_data]
        accuracies = [d['accuracy'] for d in convergence_data]
        
        plt.figure(figsize=(14, 8))
        
        # Subplot 1: Average difference
        plt.subplot(2, 1, 1)
        plt.plot(rolls, avg_differences, 'b-o', linewidth=2, markersize=6)
        plt.xlabel('Number of Rolls')
        plt.ylabel('Average Difference (%)')
        plt.title('Monte Carlo Convergence: Average Difference vs Number of Rolls')
        plt.grid(True, alpha=0.3)
        plt.yscale('log')
        
        # Subplot 2: Accuracy percentage
        plt.subplot(2, 1, 2)
        plt.plot(rolls, accuracies, 'g-o', linewidth=2, markersize=6)
        plt.xlabel('Number of Rolls')
        plt.ylabel('Accuracy (%)')
        plt.title('Monte Carlo Convergence: Accuracy vs Number of Rolls')
        plt.grid(True, alpha=0.3)
        plt.ylim(95, 100)
        
        plt.tight_layout()
        
        output_path = args.output or f"convergence_analysis_{args.max_rolls}.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"\nConvergence analysis graph saved to: {output_path}")
        plt.close()
        
        # Display convergence summary
        print(f"\nConvergence Analysis Summary:")
        print(f"  Initial accuracy ({rolls[0]:,} rolls): {accuracies[0]:.2f}%")
        print(f"  Final accuracy ({rolls[-1]:,} rolls): {accuracies[-1]:.2f}%")
        print(f"  Improvement: {accuracies[-1] - accuracies[0]:.2f}%")
        
        return 0

    def _execute_theoretical(self) -> int:
        """Execute theoretical probabilities display."""
        simulation = MonteCarloDiceSimulation()
        
        print("Theoretical Probabilities for Two Dice:")
        print("=" * 50)
        print(f"{'Sum':<4} {'Probability':<12} {'Fraction':<10} {'Percentage':<12}")
        print("-" * 50)
        
        for sum_value in range(2, 13):
            prob = simulation.theoretical_probabilities[sum_value]
            fraction = f"{sum_value-1}/36" if sum_value <= 7 else f"{13-sum_value}/36"
            print(f"{sum_value:<4} {prob:>8.2f}%     {fraction:<10} {prob:>8.2f}%")
        
        print("-" * 50)
        print("Note: Sum 7 has the highest probability (16.67%)")
        print("      Sums 2 and 12 have the lowest probability (2.78%)")
        
        return 0

    def _execute_demo(self) -> int:
        """Execute demo with different simulation sizes."""
        print("=== DEMO: Monte Carlo Dice Simulation ===\n")
        
        simulation_sizes = [1000, 10000, 100000]
        
        for size in simulation_sizes:
            print(f"Simulation with {size:,} rolls:")
            print("-" * 40)
            
            simulation = MonteCarloDiceSimulation()
            simulation.simulate_rolls(size)
            results = simulation.calculate_probabilities()
            
            # Show key results
            analysis = simulation.analyze_accuracy(results)
            print(f"  Average difference: {analysis['average_difference']:.3f}%")
            print(f"  Maximum difference: {analysis['max_difference']:.3f}%")
            print(f"  Overall accuracy: {analysis['accuracy_percentage']:.2f}%")
            
            # Show worst and best performing sums
            worst = min(results, key=lambda x: abs(x.difference))
            best = max(results, key=lambda x: abs(x.difference))
            print(f"  Best sum: {best.sum_value} (diff: {best.difference:+.2f}%)")
            print(f"  Worst sum: {worst.sum_value} (diff: {worst.difference:+.2f}%)")
            print()
        
        print("All demo simulations completed successfully!")
        print("Notice how accuracy improves with more simulations.")
        return 0


def main():
    """Main entry point for Monte Carlo Module."""
    module = MonteCarloModule()
    return module.run()


if __name__ == "__main__":
    exit(main())