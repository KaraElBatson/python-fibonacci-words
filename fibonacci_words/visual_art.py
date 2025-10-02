"""
Visual art generation from Fibonacci words
"""

from typing import Dict, List, NamedTuple, Optional, Tuple
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from PIL import Image
import re

from .fibonacci import generate_fibonacci_word, word_to_binary_array


class GridConfig(NamedTuple):
    width: int
    height: int
    cell_size: int = 1


class ArtworkData(NamedTuple):
    grid: np.ndarray
    config: GridConfig
    fib_word_data: object
    analysis: Dict


def generate_artwork(n: int, config: GridConfig) -> ArtworkData:
    """
    Generate a black-and-white grid from a Fibonacci word.
    0 = white, 1 = black
    """
    fib_word_data = generate_fibonacci_word(n)
    binary_array = word_to_binary_array(fib_word_data.word)

    # Create grid
    grid = np.zeros((config.height, config.width), dtype=int)
    array_index = 0

    for y in range(config.height):
        for x in range(config.width):
            if array_index < len(binary_array):
                grid[y, x] = binary_array[array_index]
                array_index += 1
            else:
                # If we run out of bits, wrap around
                grid[y, x] = binary_array[array_index % len(binary_array)]
                array_index += 1

    # Analyze the artwork
    black_count = np.sum(grid == 1)
    white_count = np.sum(grid == 0)
    total_cells = config.width * config.height

    analysis = {
        'black_count': int(black_count),
        'white_count': int(white_count),
        'black_percentage': (black_count / total_cells) * 100,
        'white_percentage': (white_count / total_cells) * 100,
        'pattern_counts': analyze_grid_patterns(grid)
    }

    return ArtworkData(grid, config, fib_word_data, analysis)


def analyze_grid_patterns(grid: np.ndarray) -> Dict[str, int]:
    """
    Analyze patterns in the grid.
    """
    patterns = {}
    height, width = grid.shape

    # Count horizontal pairs
    for y in range(height):
        for x in range(width - 1):
            pair = f"{grid[y, x]}{grid[y, x + 1]}"
            patterns[pair] = patterns.get(pair, 0) + 1

    # Count vertical pairs
    for y in range(height - 1):
        for x in range(width):
            pair = f"v{grid[y, x]}{grid[y + 1, x]}"
            patterns[pair] = patterns.get(pair, 0) + 1

    # Count 2x2 blocks
    for y in range(height - 1):
        for x in range(width - 1):
            block = f"{grid[y, x]}{grid[y, x + 1]}{grid[y + 1, x]}{grid[y + 1, x + 1]}"
            patterns[block] = patterns.get(block, 0) + 1

    return patterns


def grid_to_ascii(grid: np.ndarray, symbols: Optional[Dict[int, str]] = None) -> str:
    """
    Convert grid to ASCII art for console display.
    """
    if symbols is None:
        symbols = {0: '░', 1: '█'}

    ascii_lines = []
    for row in grid:
        ascii_line = ''.join(symbols[cell] for cell in row)
        ascii_lines.append(ascii_line)

    return '\n'.join(ascii_lines)


def calculate_symmetry_metrics(grid: np.ndarray) -> Dict[str, float]:
    """
    Calculate symmetry metrics for the grid.
    """
    height, width = grid.shape

    horizontal_matches = 0
    vertical_matches = 0
    diagonal_matches = 0

    # Horizontal symmetry
    for y in range(height // 2):
        for x in range(width):
            if grid[y, x] == grid[height - 1 - y, x]:
                horizontal_matches += 1

    # Vertical symmetry
    for y in range(height):
        for x in range(width // 2):
            if grid[y, x] == grid[y, width - 1 - x]:
                vertical_matches += 1

    # Diagonal symmetry
    min_dim = min(height, width)
    for i in range(min_dim):
        for j in range(min_dim - i):
            if grid[i, j] == grid[j, i]:
                diagonal_matches += 1

    total_horizontal = (height // 2) * width
    total_vertical = height * (width // 2)
    total_diagonal = (min_dim * (min_dim + 1)) // 2

    return {
        'horizontal_symmetry': horizontal_matches / total_horizontal if total_horizontal > 0 else 0,
        'vertical_symmetry': vertical_matches / total_vertical if total_vertical > 0 else 0,
        'diagonal_symmetry': diagonal_matches / total_diagonal if total_diagonal > 0 else 0
    }


def find_repeating_patterns(grid: np.ndarray, min_pattern_length: int = 2) -> List[str]:
    """
    Find repeating patterns in the grid.
    """
    height, width = grid.shape
    patterns = []

    # Convert grid to a single string for pattern analysis
    grid_string = ''.join(map(str, grid.flatten()))

    # Look for repeating patterns
    for length in range(min_pattern_length, min(len(grid_string) // 2, 10)):
        for i in range(len(grid_string) - length + 1):
            pattern = grid_string[i:i + length]

            # Count occurrences
            count = grid_string.count(pattern)

            if count > 1:
                patterns.append(f"{pattern} (appears {count} times)")

    return list(set(patterns))  # Remove duplicates


def plot_artwork(artwork: ArtworkData, save_path: Optional[str] = None) -> None:
    """
    Plot the artwork using matplotlib.
    """
    plt.figure(figsize=(10, 8))

    # Create custom colormap
    colors = ['white', 'black']
    cmap = ListedColormap(colors)

    # Plot the grid
    plt.imshow(artwork.grid, cmap=cmap, interpolation='nearest')
    plt.title(f'Fibonacci Word F{artwork.fib_word_data.n} Art\n{artwork.config.width}x{artwork.config.height} grid')
    plt.axis('off')

    # Add colorbar
    cbar = plt.colorbar(ticks=[0, 1])
    cbar.set_ticklabels(['White (0)', 'Black (1)'])

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()


def create_image_from_grid(grid: np.ndarray, cell_size: int = 20) -> Image.Image:
    """
    Create a PIL Image from the grid.
    """
    height, width = grid.shape

    # Create RGB image
    img_array = np.zeros((height * cell_size, width * cell_size, 3), dtype=np.uint8)

    # Fill the image
    for y in range(height):
        for x in range(width):
            color = 255 if grid[y, x] == 0 else 0  # White for 0, black for 1
            img_array[y * cell_size:(y + 1) * cell_size,
                      x * cell_size:(x + 1) * cell_size] = color

    return Image.fromarray(img_array)


def save_artwork_as_image(artwork: ArtworkData, filename: str, cell_size: int = 20) -> None:
    """
    Save artwork as an image file.
    """
    img = create_image_from_grid(artwork.grid, cell_size)
    img.save(filename)


def create_artwork_comparison(n_values: List[int], grid_size: Tuple[int, int] = (20, 10)) -> Dict[int, ArtworkData]:
    """
    Create multiple artworks for comparison.
    """
    artworks = {}
    config = GridConfig(grid_size[0], grid_size[1])

    for n in n_values:
        artworks[n] = generate_artwork(n, config)

    return artworks


def analyze_artwork_series(artworks: Dict[int, ArtworkData]) -> Dict[str, List]:
    """
    Analyze a series of artworks.
    """
    analysis = {
        'n_values': list(artworks.keys()),
        'black_percentages': [],
        'white_percentages': [],
        'horizontal_symmetry': [],
        'vertical_symmetry': [],
        'diagonal_symmetry': []
    }

    for n in sorted(artworks.keys()):
        artwork = artworks[n]
        symmetry = calculate_symmetry_metrics(artwork.grid)

        analysis['black_percentages'].append(artwork.analysis['black_percentage'])
        analysis['white_percentages'].append(artwork.analysis['white_percentage'])
        analysis['horizontal_symmetry'].append(symmetry['horizontal_symmetry'])
        analysis['vertical_symmetry'].append(symmetry['vertical_symmetry'])
        analysis['diagonal_symmetry'].append(symmetry['diagonal_symmetry'])

    return analysis


def plot_artwork_analysis(analysis: Dict[str, List], save_path: Optional[str] = None) -> None:
    """
    Plot analysis results for a series of artworks.
    """
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

    n_values = analysis['n_values']

    # Color percentages
    ax1.plot(n_values, analysis['black_percentages'], 'k-', label='Black %', linewidth=2)
    ax1.plot(n_values, analysis['white_percentages'], 'gray', label='White %', linewidth=2)
    ax1.set_xlabel('n')
    ax1.set_ylabel('Percentage')
    ax1.set_title('Color Distribution')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Symmetry metrics
    ax2.plot(n_values, analysis['horizontal_symmetry'], 'r-', label='Horizontal', linewidth=2)
    ax2.plot(n_values, analysis['vertical_symmetry'], 'g-', label='Vertical', linewidth=2)
    ax2.plot(n_values, analysis['diagonal_symmetry'], 'b-', label='Diagonal', linewidth=2)
    ax2.set_xlabel('n')
    ax2.set_ylabel('Symmetry Score')
    ax2.set_title('Symmetry Analysis')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # Combined metrics
    ax3.bar(n_values, analysis['black_percentages'], alpha=0.7, label='Black %')
    ax3_twin = ax3.twinx()
    ax3_twin.plot(n_values, analysis['horizontal_symmetry'], 'r-', label='Horizontal Symmetry', linewidth=2)
    ax3.set_xlabel('n')
    ax3.set_ylabel('Black Percentage', color='black')
    ax3_twin.set_ylabel('Symmetry Score', color='red')
    ax3.set_title('Combined Metrics')
    ax3.grid(True, alpha=0.3)

    # Pattern complexity
    pattern_counts = []
    for i, n in enumerate(n_values):
        artwork = generate_artwork(n, GridConfig(20, 10))
        patterns = find_repeating_patterns(artwork.grid)
        pattern_counts.append(len(patterns))

    ax4.plot(n_values, pattern_counts, 'purple', linewidth=2)
    ax4.set_xlabel('n')
    ax4.set_ylabel('Number of Repeating Patterns')
    ax4.set_title('Pattern Complexity')
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()


if __name__ == "__main__":
    # Demo
    print("Generating Fibonacci Word Art...")
    config = GridConfig(20, 10)
    artwork = generate_artwork(10, config)

    print("ASCII Art:")
    print(grid_to_ascii(artwork.grid))

    print("\nAnalysis:")
    print(f"Black squares: {artwork.analysis['black_count']} ({artwork.analysis['black_percentage']:.1f}%)")
    print(f"White squares: {artwork.analysis['white_count']} ({artwork.analysis['white_percentage']:.1f}%)")

    symmetry = calculate_symmetry_metrics(artwork.grid)
    print(f"Horizontal symmetry: {symmetry['horizontal_symmetry']:.1%}")
    print(f"Vertical symmetry: {symmetry['vertical_symmetry']:.1%}")
    print(f"Diagonal symmetry: {symmetry['diagonal_symmetry']:.1%}")

    patterns = find_repeating_patterns(artwork.grid)
    if patterns:
        print(f"\nRepeating patterns found:")
        for pattern in patterns[:5]:  # Show first 5
            print(f"- {pattern}")

    # Save as image
    save_artwork_as_image(artwork, "fibonacci_art_f10.png", cell_size=20)
    print(f"\nArtwork saved as 'fibonacci_art_f10.png'")