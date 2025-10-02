# Fibonacci Words in Art and Music - Python Edition

A Python project exploring the artistic applications of Fibonacci words in visual art and music generation.

## Overview

This project demonstrates how Fibonacci words - mathematical sequences with fascinating properties - can be used to create compelling visual art and musical compositions. The absence of "00" and "111" patterns creates balanced, self-similar structures that exhibit both randomness and order.

## Features

### 🎨 Visual Art Generation
- Generate black-and-white grid patterns from Fibonacci words
- Map 0 → white squares, 1 → black squares
- Analyze symmetry, repetition, and structure
- Export to PNG images and ASCII art format
- Create comparative visualizations

### 🎵 Music Generation
- Convert Fibonacci words to melodic sequences
- Map 0 → step down, 1 → step up
- Generate MIDI files for playback
- Compare with random sequences
- Visualize melody contours and compare with random sequences

### 📊 Comprehensive Analysis
- Entropy and complexity calculations
- Self-similarity measurements
- Fractal dimension analysis
- Statistical analysis (mean, variance, skewness, kurtosis)
- Pattern detection and validation
- Artistic potential assessment

## Installation

```bash
# Clone the repository
git clone https://github.com/KaraElBatson/python-fibonacci-words.git
cd python-fibonacci-words

# Install dependencies
pip install -r requirements.txt

# Or install in development mode
pip install -e .
```

## Usage

### Basic Fibonacci Word Generation

```python
from fibonacci_words import generate_fibonacci_word

fib_word = generate_fibonacci_word(10)
print(fib_word.word)  # "0100101001001010010100100101001001010010100100101001010"
print(fib_word.length)  # 55
```

### Visual Art Generation

```python
from fibonacci_words import generate_artwork, GridConfig, save_artwork_as_image

# Create artwork
config = GridConfig(width=20, height=10)
artwork = generate_artwork(10, config)

# Save as image
save_artwork_as_image(artwork, "fibonacci_art.png", cell_size=20)

# Get ASCII representation
from fibonacci_words import grid_to_ascii
ascii_art = grid_to_ascii(artwork.grid)
print(ascii_art)
```

### Music Generation

```python
from fibonacci_words import generate_music_sequence, MusicConfig, export_to_midi

# Create music sequence
config = MusicConfig(
    start_note=60,    # Middle C
    step_size=2,      # Whole steps
    sequence_length=32,
    min_note=48,      # C below middle C
    max_note=84       # C above middle C
)
sequence = generate_music_sequence(10, config)

# Export as MIDI file
export_to_midi(sequence, "fibonacci_music.mid")

# Get MIDI data as string
from fibonacci_words import export_to_midi_string
midi_info = export_to_midi_string(sequence)
print(midi_info)
```

### Analysis

```python
from fibonacci_words import analyze_fibonacci_word, compare_fibonacci_words

# Single word analysis
analysis = analyze_fibonacci_word(10)
print(f"Entropy: {analysis.entropy}")
print(f"Complexity: {analysis.complexity}")
print(f"Self-similarity: {analysis.self_similarity}")

# Compare multiple words
comparison = compare_fibonacci_words([6, 8, 10, 12])
for word_analysis in comparison['words']:
    print(f"F{word_analysis.n}: Visual={word_analysis.artistic_assessment['visual']['structure_score']:.2f}")

# Get recommendations
for rec in comparison['recommendations']:
    print(f"- {rec}")
```

## Running Demos

### Standard Demo Mode
```bash
python main.py
```

### Interactive Mode
```bash
python main.py interactive
```

The interactive mode allows you to experiment with different parameters:
- `fib <n>` - Generate Fibonacci word F<n>
- `art <n> <w> <h>` - Create visual art (width x height)
- `music <n> <len>` - Generate music sequence
- `analyze <n>` - Analyze Fibonacci word
- `compare <n1> <n2>` - Compare two Fibonacci words

## Demo Output Examples

### Visual Art
```
🎨 Demo 2: Visual Art Generation
---------------------------------
Fibonacci Word F10 Visual Art (20x10 grid):

ASCII Art (0=░, 1=█):
░█░░█░█░░█░░█░█░░█░█
░░█░░█░█░░█░░█░█░░█░
█░░█░░█░█░░█░█░░█░░█
░█░░█░░█░█░░█░█░░█░░
█░█░░█░░█░█░░█░█░░█░
░█░█░░█░█░░█░░█░█░░█
░░█░█░░█░█░░█░░█░█░░
█░░█░█░░█░█░░█░░█░█░
░█░█░░█░░█░█░░█░░█░█
░░█░█░░█░░█░█░░█░░█░
```

### Music Generation
```
🎵 Demo 3: Music Generation
----------------------------
Fibonacci Word F8 Music Sequence (32 notes):
Starting note: C4 (MIDI 60)
Fibonacci prefix: 010010100100101001010

First 16 notes:
 1. C4 (60) → 0
 2. A#3 (58) ↓ 2
 3. C4 (60) ↑ 2
 4. A#3 (58) ↓ 2
 5. G#3 (56) ↓ 2
 6. A#3 (58) ↑ 2
 7. G#3 (56) ↓ 2
 8. A#3 (58) ↑ 2
 9. G#3 (56) ↓ 2
10. F#3 (54) ↓ 2
11. G#3 (56) ↑ 2
12. F#3 (54) ↓ 2
13. E3 (52) ↓ 2
14. F#3 (54) ↑ 2
15. E3 (52) ↓ 2
16. F#3 (54) ↑ 2
```

### Analysis
```
📈 Demo 4: Comprehensive Analysis
----------------------------------
Comparative Analysis of Fibonacci Words:
n	Length	Entropy	Complexity	Visual	Musical
----------------------------------------------------
6	8	0.954	0.250	1.00	1.00
8	21	0.959	0.095	1.00	1.00
10	55	0.959	0.036	1.00	1.00
12	144	0.959	0.014	1.00	1.00
15	610	0.959	0.003	1.00	1.00
```

## Mathematical Background

Fibonacci words are defined as:
- F₁ = "1"
- F₂ = "0"
- F(n) = F(n-1) + F(n-2) for n > 2

Key properties:
- **No "00" patterns**: Prevents large white areas in visual art
- **No "111" patterns**: Prevents large black areas in visual art
- **Self-similarity**: Patterns repeat at different scales
- **Balanced structure**: Natural aesthetic appeal

## Advanced Features

### Fractal Analysis
```python
from fibonacci_words.analysis import fractal_dimension_analysis

fractal_dim = fractal_dimension_analysis(fib_word.word)
print(f"Box-counting dimension: {fractal_dim['box_counting_dim']}")
```

### Statistical Analysis
```python
from fibonacci_words.analysis import statistical_analysis

stats = statistical_analysis(fib_word.word)
print(f"Skewness: {stats['skewness']}")
print(f"Kurtosis: {stats['kurtosis']}")
```

### Artistic Assessment
```python
from fibonacci_words.analysis import comprehensive_artistic_analysis

analysis = comprehensive_artistic_analysis(10)
print(f"Visual structure score: {analysis['basic_analysis'].artistic_assessment['visual']['structure_score']}")
print(f"Musical potential: {analysis['basic_analysis'].artistic_assessment['musical']['melodic_potential']}")
```

## Dependencies

- `numpy >= 1.21.0` - Numerical computing
- `matplotlib >= 3.5.0` - Plotting and visualization
- `Pillow >= 9.0.0` - Image processing
- `midiutil >= 1.2.1` - MIDI file creation
- `scipy >= 1.7.0` - Statistical analysis

## Project Structure

```
python-fibonacci-words/
├── fibonacci_words/
│   ├── __init__.py          # Package initialization
│   ├── fibonacci.py         # Core Fibonacci word generation
│   ├── visual_art.py        # Visual art generation and analysis
│   ├── music.py            # Music sequence generation
│   └── analysis.py         # Comprehensive analysis tools
├── main.py                 # Main interface and demos
├── requirements.txt        # Python dependencies
├── setup.py               # Package setup
└── README.md              # This file
```

## Examples and Use Cases

### Textile Design
```python
# Create pattern for textile design
from fibonacci_words import generate_artwork, GridConfig

# Create a repeating pattern
config = GridConfig(width=32, height=32)
artwork = generate_artwork(12, config)
save_artwork_as_image(artwork, "textile_pattern.png", cell_size=10)
```

### Musical Composition
```python
# Generate multiple sequences for composition
from fibonacci_words import generate_music_sequence, MusicConfig

config = MusicConfig(60, 1, 64, 36, 96)  # Wider range
melody = generate_music_sequence(15, config)
export_to_midi(melody, "composition_f15.mid")
```

### Educational Demonstrations
```python
# Show convergence to golden ratio
from fibonacci_words.fibonacci import golden_ratio_convergence

ratios = golden_ratio_convergence(range(5, 20))
print(f"Convergence to φ: {ratios[-1]:.6f}")
```

## Performance Considerations

- Fibonacci words grow exponentially - be cautious with large n values
- Visual art generation is O(n²) for grid creation
- Music generation is O(n) for sequence creation
- Analysis operations vary in complexity from O(n) to O(n²)

## Contributing

Feel free to experiment with:
- Different mapping strategies (colors, musical intervals)
- Additional analysis methods
- Export formats (SVG, PDF, other audio formats)
- Integration with other artistic tools
- Performance optimizations

## License

MIT License - feel free to use this project for educational and artistic purposes.

## Acknowledgments

This project is inspired by the mathematical beauty of Fibonacci sequences and their applications in art and music. The constraints of Fibonacci words (no "00" or "111") create naturally appealing patterns that bridge mathematics and art.