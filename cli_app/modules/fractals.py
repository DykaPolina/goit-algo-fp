"""
Fractals Module - Pythagorean Tree Fractal Generation
Implements recursive Pythagorean tree fractal visualization using matplotlib.
"""

import argparse
import math
import time
from typing import Tuple, List, Optional, Dict, Any
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

from ..core.base_module import BaseModule
from ..core.exceptions import ModuleError


class PythagorasTree:
    """
    Pythagoras tree fractal generator using recursion.

    Geometry notes (classic construction):
    - The child squares sit on the TOP edge of the parent square (from D -> C).
    - If ratio = cos(theta), then the right child size is sin(theta), and the
      two children form a right triangle on the parent's "roof".
    - Left child angle:   angle + theta
    - Right child angle:  angle + theta - pi/2
    """

    def __init__(
        self,
        depth: int,
        base: int = 200,
        angle: float = 45.0,
        angle_left: Optional[float] = None,
        angle_right: Optional[float] = None,
        ratio: float = 0.7,
        palette: str = "classic",
        background: str = "white",
        margin: int = 24,
    ):
        self.depth = depth
        self.base = base

        self.angle = math.radians(angle)
        self.angle_left = math.radians(angle_left) if angle_left is not None else self.angle
        self.angle_right = math.radians(angle_right) if angle_right is not None else self.angle

        self.ratio = ratio
        self.palette = palette
        self.background = background
        self.margin = margin

        self.width, self.height, self.scale_factor = self._calculate_canvas_size()
        self.scaled_base = self.base * self.scale_factor
        self.colors = self._setup_palette()

    def _calculate_canvas_size(self) -> Tuple[int, int, float]:
        if self.depth > 15:
            scale_factor = 0.8 ** (self.depth - 15)
        else:
            scale_factor = 1.0

        base_scaled = self.base * scale_factor
        max_span = base_scaled * (1.5 ** (self.depth // 2))

        max_size = 6000
        width = int(min(max_span, max_size) + 2 * self.margin)
        height = int(min(max_span, max_size) + 2 * self.margin)

        return width, height, scale_factor

    def _setup_palette(self) -> List[str]:
        if self.palette == "classic":
            return ["#2E8B57", "#3CB371", "#20B2AA", "#00CED1", "#87CEEB", "#98FB98"]
        if self.palette == "mono":
            return ["#000000", "#333333", "#666666", "#999999", "#CCCCCC", "#F0F0F0"]
        if self.palette == "viridis":
            return ["#440154", "#482777", "#3F4A8A", "#31678E", "#26838F", "#1F9D8A"]
        if self.palette == "sunset":
            return ["#FF6B6B", "#FF8E53", "#FF6B9D", "#C44569", "#F8B500", "#FF9F43"]
        if self.palette == "ocean":
            return ["#0066CC", "#0080FF", "#00BFFF", "#87CEEB", "#B0E0E6", "#E0F6FF"]
        if self.palette == "forest":
            return ["#2D5016", "#3E7B3E", "#5A9F5A", "#7BC47F", "#9ED5A3", "#C1E7C7"]
        if self.palette == "autumn":
            return ["#8B4513", "#CD853F", "#DEB887", "#F4A460", "#FFD700", "#FFA500"]
        if self.palette == "purple":
            return ["#4B0082", "#6A0DAD", "#8A2BE2", "#9932CC", "#BA55D3", "#DDA0DD"]
        if self.palette == "fire":
            return ["#8B0000", "#DC143C", "#FF4500", "#FF6347", "#FF7F50", "#FFA07A"]
        return ["#2E8B57", "#3CB371", "#20B2AA", "#00CED1", "#87CEEB", "#98FB98"]

    def _get_color(self, level: int) -> str:
        return self.colors[min(level, len(self.colors) - 1)]

    def _draw_square(self, ax, x: float, y: float, size: float, angle: float, color: str, level: int) -> None:
        cos_a = math.cos(angle)
        sin_a = math.sin(angle)
        vertices = np.array([[0, 0], [size, 0], [size, size], [0, size]])
        rot = np.array([[cos_a, -sin_a], [sin_a, cos_a]])
        rotated = vertices @ rot.T
        rotated[:, 0] += x
        rotated[:, 1] += y

        square = patches.Polygon(
            rotated, closed=True, facecolor=color, edgecolor="black", linewidth=0.5, zorder=level
        )
        ax.add_patch(square)

    def _corners(self, x: float, y: float, size: float, angle: float):
        ux, uy = size * math.cos(angle), size * math.sin(angle)
        vx, vy = -size * math.sin(angle), size * math.cos(angle)
        A = (x, y)
        B = (x + ux, y + uy)
        D = (x + vx, y + vy)
        C = (B[0] + vx, B[1] + vy)
        return A, B, C, D

    def _draw_tree_recursive(self, ax, x: float, y: float, size: float, angle: float, level: int) -> None:
        if level >= self.depth or size < 0.1:
            return

        self._draw_square(ax, x, y, size, angle, self._get_color(level), level)
        _, _, C, D = self._corners(x, y, size, angle)

        left_size = size * self.ratio
        right_size = size * math.sqrt(max(0.0, 1.0 - self.ratio**2))
        left_angle = angle + self.angle_left
        right_angle = angle + self.angle_right - math.pi / 2.0

        left_x, left_y = D
        right_x = C[0] - right_size * math.cos(right_angle)
        right_y = C[1] - right_size * math.sin(right_angle)

        self._draw_tree_recursive(ax, left_x, left_y, left_size, left_angle, level + 1)
        self._draw_tree_recursive(ax, right_x, right_y, right_size, right_angle, level + 1)

    def draw(self, output_path: str) -> Dict[str, Any]:
        start_time = time.time()
        fig, ax = plt.subplots(1, 1, figsize=(self.width / 100, self.height / 100))

        # background
        if self.background == "transparent":
            ax.set_facecolor("none")
            fig.patch.set_facecolor("none")
        elif isinstance(self.background, str) and self.background.startswith("#"):
            ax.set_facecolor(self.background)
        else:
            ax.set_facecolor("white")

        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ("top", "right", "bottom", "left"):
            ax.spines[spine].set_visible(False)

        start_x = self.width / 2 - self.scaled_base / 2
        start_y = self.margin
        start_angle = 0.0

        self._xmin, self._xmax = float("inf"), float("-inf")
        self._ymin, self._ymax = float("inf"), float("-inf")

        def _draw_square_with_bbox(ax, x, y, size, angle, color, level):
            cos_a = math.cos(angle)
            sin_a = math.sin(angle)
            verts = np.array([[0, 0], [size, 0], [size, size], [0, size]])
            rot = np.array([[cos_a, -sin_a], [sin_a, cos_a]])
            rotated = verts @ rot.T
            rotated[:, 0] += x
            rotated[:, 1] += y

            self._xmin = min(self._xmin, rotated[:, 0].min())
            self._xmax = max(self._xmax, rotated[:, 0].max())
            self._ymin = min(self._ymin, rotated[:, 1].min())
            self._ymax = max(self._ymax, rotated[:, 1].max())

            square = patches.Polygon(rotated, closed=True, facecolor=color, edgecolor="black", linewidth=0.5, zorder=level)
            ax.add_patch(square)

        old_draw_square = self._draw_square
        self._draw_square = _draw_square_with_bbox

        self._draw_tree_recursive(ax, start_x, start_y, self.scaled_base, start_angle, 0)

        self._draw_square = old_draw_square

        pad = self.margin
        if self._xmin == float("inf") or self._xmax == float("-inf"):
            center_x = start_x + self.scaled_base / 2
            center_y = start_y + self.scaled_base / 2
            size = self.scaled_base + 2 * pad
            ax.set_xlim(center_x - size/2, center_x + size/2)
            ax.set_ylim(center_y - size/2, center_y + size/2)
        else:
            ax.set_xlim(self._xmin - pad, self._xmax + pad)
            ax.set_ylim(self._ymin - pad, self._ymax + pad)

        ax.set_aspect("equal")
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches="tight",
                    facecolor=fig.get_facecolor(), edgecolor="none", pad_inches=0.1)
        plt.close()

        elapsed_ms = (time.time() - start_time) * 1000
        return {"width": self.width, "height": self.height, "depth": self.depth,
                "elapsed_ms": round(elapsed_ms, 2)}


class FractalsModule(BaseModule):

    @property
    def name(self) -> str:
        return "fractals"

    @property
    def description(self) -> str:
        return "Fractal generation: Pythagorean tree fractal using recursion"

    @property
    def version(self) -> str:
        return "1.0.0"

    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        subparsers = parser.add_subparsers(dest="operation", help="Available operations")
        tree_parser = subparsers.add_parser("pythagorean", help="Generate Pythagorean tree fractal")
        tree_parser.add_argument("--depth", type=int, default=8,
                                 help="Recursion depth (recommended: 1-12, default: 8)")
        tree_parser.add_argument("--output", type=str, default="pythagorean_tree.png",
                                 help="Output file path (default: pythagorean_tree.png)")
        tree_parser.add_argument("--base-size", type=int, default=200,
                                 help="Base square size in pixels (default: 200)")
        tree_parser.add_argument("--angle", type=float, default=45.0,
                                 help="Branch angle in degrees (default: 45.0)")
        tree_parser.add_argument("--ratio", type=float, default=0.7,
                                 help="Size ratio for left child (0 < ratio < 1, default: 0.7)")
        tree_parser.add_argument("--palette", type=str,
                                 choices=["classic", "mono", "viridis", "sunset",
                                          "ocean", "forest", "autumn", "purple", "fire"],
                                 default="classic", help="Color palette (default: classic)")
        tree_parser.add_argument("--background", type=str, default="white",
                                 help="Background color: white, transparent, or hex color (default: white)")
        subparsers.add_parser("demo", help="Generate demo fractals with different settings")

    def validate_arguments(self, args: argparse.Namespace) -> None:
        if hasattr(args, 'depth') and args.depth is not None:
            if args.depth < 1:
                raise ValueError("Depth must be at least 1")
            if args.depth > 15:
                raise ValueError("Depth should not exceed 15 for performance reasons")
        if hasattr(args, 'ratio') and args.ratio:
            if args.ratio <= 0 or args.ratio >= 1:
                raise ValueError("Ratio must be between 0 and 1")
        if hasattr(args, 'angle') and args.angle:
            if args.angle < 0 or args.angle > 90:
                raise ValueError("Angle should be between 0 and 90 degrees")
        if hasattr(args, 'base_size') and args.base_size:
            if args.base_size < 10 or args.base_size > 1000:
                raise ValueError("Base size should be between 10 and 1000 pixels")

    def execute(self, args: argparse.Namespace) -> int:
        try:
            self.logger.info("Starting Fractals module execution")
            print(f"=== {self.name.upper()} ===")
            print(f"Description: {self.description}")
            print(f"Version: {self.version}\n")
            operation = getattr(args, 'operation', None)

            if operation == "pythagorean":
                return self._execute_pythagorean_tree(args)
            elif operation == "demo":
                return self._execute_demo()
            else:
                print("Please specify an operation: pythagorean or demo")
                return 1
        except Exception as e:
            self.logger.error(f"Error in Fractals execution: {str(e)}")
            raise ModuleError(self.name, str(e))

    def _execute_pythagorean_tree(self, args: argparse.Namespace) -> int:
        print("Generating Pythagorean Tree Fractal...")
        print(f"Depth: {args.depth}")
        print(f"Base size: {args.base_size} pixels")
        print(f"Angle: {args.angle}°")
        print(f"Ratio: {args.ratio}")
        print(f"Palette: {args.palette}")
        print(f"Background: {args.background}\n")

        tree = PythagorasTree(depth=args.depth, base=args.base_size, angle=args.angle,
                              ratio=args.ratio, palette=args.palette, background=args.background)

        try:
            result = tree.draw(args.output)
            print("✅ Fractal generated successfully!")
            print(f"Output file: {args.output}")
            print(f"Image size: {result['width']} x {result['height']} pixels")
            print(f"Generation time: {result['elapsed_ms']} ms")
            print(f"Recursion depth: {result['depth']}")

            output_path = Path(args.output)
            if output_path.exists():
                file_size = output_path.stat().st_size
                print(f"File size: {file_size:,} bytes")
            else:
                print("⚠️  Warning: Output file was not created")
                return 1
            return 0
        except Exception as e:
            print(f"❌ Error generating fractal: {str(e)}")
            return 1

    def _execute_demo(self) -> int:
        print("=== DEMO: Pythagorean Tree Fractals ===\n")
        demos = [
            {"name": "Classic Tree (Depth 6)", "depth": 6, "palette": "classic", "output": "demo_classic.png"},
            {"name": "Deep Tree (Depth 8)", "depth": 8, "palette": "sunset", "output": "demo_deep.png"},
            {"name": "Ocean Colors (Depth 7)", "depth": 7, "palette": "ocean", "output": "demo_ocean.png"},
            {"name": "Autumn Colors (Depth 5)", "depth": 5, "palette": "autumn", "output": "demo_autumn.png"},
        ]

        for i, demo in enumerate(demos, 1):
            print(f"{i}. {demo['name']}\n{'-'*40}")
            tree = PythagorasTree(depth=demo['depth'], base=150, angle=45.0,
                                  ratio=0.7, palette=demo['palette'], background="white")
            try:
                result = tree.draw(demo['output'])
                print(f"✅ Generated: {demo['output']}")
                print(f"   Size: {result['width']} x {result['height']} pixels")
                print(f"   Time: {result['elapsed_ms']} ms\n")
            except Exception as e:
                print(f"❌ Error generating {demo['name']}: {str(e)}\n")
                return 1

        print("All demo fractals generated successfully!\nCheck the generated PNG files to see the results.")
        return 0


def main():
    """Main entry point for Fractals Module."""
    module = FractalsModule()
    return module.run()


if __name__ == "__main__":
    exit(main())