"""
Fibonacci Words in Art and Music

A Python package for exploring the artistic applications of Fibonacci words.
"""

__version__ = "1.0.0"
__author__ = ""

from .fibonacci import generate_fibonacci_word, get_fibonacci_word_prefix, validate_fibonacci_word
from .visual_art import generate_artwork, grid_to_ascii, calculate_symmetry_metrics, find_repeating_patterns
from .music import generate_music_sequence, generate_random_comparison, midi_to_note_name, export_to_midi_string, visualize_melody
from .analysis import analyze_fibonacci_word, compare_fibonacci_words

__all__ = [
    'generate_fibonacci_word',
    'get_fibonacci_word_prefix',
    'validate_fibonacci_word',
    'generate_artwork',
    'grid_to_ascii',
    'calculate_symmetry_metrics',
    'find_repeating_patterns',
    'generate_music_sequence',
    'generate_random_comparison',
    'midi_to_note_name',
    'export_to_midi_string',
    'visualize_melody',
    'analyze_fibonacci_word',
    'compare_fibonacci_words'
]