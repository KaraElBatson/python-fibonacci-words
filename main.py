#!/usr/bin/env python3
"""
Main interface for Fibonacci Words Art & Music Project
Demonstrates the artistic applications of Fibonacci words
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from fibonacci_words import (
    generate_fibonacci_word, get_fibonacci_word_prefix, validate_fibonacci_word,
    generate_artwork, grid_to_ascii, calculate_symmetry_metrics, find_repeating_patterns,
    generate_music_sequence, generate_random_comparison, midi_to_note_name, export_to_midi_string, visualize_melody,
    analyze_fibonacci_word, compare_fibonacci_words
)

from fibonacci_words.visual_art import GridConfig, plot_artwork, save_artwork_as_image
from fibonacci_words.music import MusicConfig, export_to_midi, plot_melody_comparison

def demo_fibonacci_words():
    """Demo 1: Basic Fibonacci Word Generation"""
    print("📊 Demo 1: Fibonacci Word Generation")
    print("------------------------------------")

    for n in range(1, 9):
        fib_word = generate_fibonacci_word(n)
        word_display = fib_word.word if len(fib_word.word) <= 30 else fib_word.word[:27] + "..."
        print(f"F{n}: {word_display} (length: {fib_word.length})")

    print("\nValidation checks:")
    for n in range(5, 11):
        fib_word = generate_fibonacci_word(n)
        is_valid = validate_fibonacci_word(fib_word.word)
        print(f"F{n}: {'✅ Valid' if is_valid else '❌ Invalid'} (no \"00\" or \"111\")")

    print("\n")


def demo_visual_art():
    """Demo 2: Visual Art Generation"""
    print("🎨 Demo 2: Visual Art Generation")
    print("---------------------------------")

    n = 10
    config = GridConfig(20, 10)

    artwork = generate_artwork(n, config)
    symmetry = calculate_symmetry_metrics(artwork.grid)
    patterns = find_repeating_patterns(artwork.grid, 2)

    print(f"Fibonacci Word F{n} Visual Art ({config.width}x{config.height} grid):")
    print("\nASCII Art (0=░, 1=█):")
    print(grid_to_ascii(artwork.grid))
    print("\nAnalysis:")
    print(f"- Black squares: {artwork.analysis['black_count']} ({artwork.analysis['black_percentage']:.1f}%)")
    print(f"- White squares: {artwork.analysis['white_count']} ({artwork.analysis['white_percentage']:.1f}%)")
    print(f"- Horizontal symmetry: {symmetry['horizontal_symmetry']:.1%}")
    print(f"- Vertical symmetry: {symmetry['vertical_symmetry']:.1%}")
    print(f"- Diagonal symmetry: {symmetry['diagonal_symmetry']:.1%}")

    if patterns:
        print("\nRepeating patterns found:")
        for pattern in patterns[:5]:
            print(f"- {pattern}")
    else:
        print("\nNo significant repeating patterns found")

    # Save as image
    save_artwork_as_image(artwork, "fibonacci_art_f10.png", cell_size=20)
    print(f"\nArtwork saved as 'fibonacci_art_f10.png'")
    print("\n")


def demo_music_generation():
    """Demo 3: Music Generation"""
    print("🎵 Demo 3: Music Generation")
    print("----------------------------")

    n = 8
    config = MusicConfig(60, 2, 32, 48, 84)  # Middle C, whole steps, 32 notes

    sequence = generate_music_sequence(n, config)
    comparison = generate_random_comparison(n, config)

    print(f"Fibonacci Word F{n} Music Sequence (32 notes):")
    print(f"Starting note: {midi_to_note_name(config.start_note)} (MIDI {config.start_note})")
    print(f"Fibonacci prefix: {sequence.fib_word_data['prefix']}")
    print("\nFirst 16 notes:")
    for i, (note, prev_note) in enumerate(zip(sequence.notes[:16], [config.start_note] + sequence.notes[:15])):
        note_name = midi_to_note_name(note)
        interval = note - prev_note
        direction = "↑" if interval > 0 else "↓" if interval < 0 else "→"
        print(f"{i+1:2d}. {note_name} ({note:2d}) {direction} {abs(interval):2d}")

    print("\nAnalysis:")
    print(f"- Note range: {sequence.analysis['note_range']} semitones")
    print(f"- Unique notes: {sequence.analysis['unique_notes']}")
    print(f"- Direction changes: {sequence.analysis['direction_changes']}")

    print("\nComparison with Random Sequence:")
    print(f"- Range difference: {comparison['comparison']['range_difference']} semitones")
    print(f"- Unique notes difference: {comparison['comparison']['unique_notes_difference']}")
    print(f"- Direction changes difference: {comparison['comparison']['direction_change_difference']}")
    print(f"- Pattern diversity: Fibonacci={comparison['comparison']['pattern_diversity']['fibonacci']}, Random={comparison['comparison']['pattern_diversity']['random']}")

    # Export MIDI
    export_to_midi(sequence, "fibonacci_music_f8.mid")
    print(f"\nMIDI file saved as 'fibonacci_music_f8.mid'")
    print("\n")


def demo_comprehensive_analysis():
    """Demo 4: Comprehensive Analysis"""
    print("📈 Demo 4: Comprehensive Analysis")
    print("----------------------------------")

    n_values = [6, 8, 10, 12, 15]
    comparison = compare_fibonacci_words(n_values)

    print("Comparative Analysis of Fibonacci Words:")
    print("n\tLength\tEntropy\tComplexity\tVisual\tMusical")
    print("-" * 60)

    for word_analysis in comparison['words']:
        print(f"{word_analysis.n}\t{word_analysis.length}\t{word_analysis.entropy:.3f}\t{word_analysis.complexity:.3f}\t{word_analysis.artistic_assessment['visual']['structure_score']:.2f}\t{word_analysis.artistic_assessment['musical']['melodic_potential']:.2f}")

    print("\nTrends:")
    print(f"- Entropy: {comparison['trends']['entropy_trend']}")
    print(f"- Complexity: {comparison['trends']['complexity_trend']}")
    print(f"- Structure: {comparison['trends']['structure_trend']}")

    print("\nRecommendations:")
    for rec in comparison['recommendations']:
        print(f"- {rec}")

    print("\n")

    # Detailed analysis of F10
    f10_analysis = analyze_fibonacci_word(10)
    print(f"Detailed Analysis of F{f10_analysis.n}:")
    print(f"- Word: {f10_analysis.word[:50]}... ({f10_analysis.length} symbols)")
    print(f"- Valid: {f10_analysis.validation['is_valid']}")
    print(f"- 0/1 ratio: {f10_analysis.statistics['zero_ratio']:.1%} / {f10_analysis.statistics['one_ratio']:.1%}")
    print(f"- Entropy: {f10_analysis.entropy:.4f} bits")
    print(f"- Complexity: {f10_analysis.complexity:.4f}")
    print(f"- Self-similarity: {f10_analysis.self_similarity:.4f}")
    print(f"- Visual structure score: {f10_analysis.artistic_assessment['visual']['structure_score']:.2f}")
    print(f"- Musical melodic potential: {f10_analysis.artistic_assessment['musical']['melodic_potential']:.2f}")

    print("\n")


def demo_interactive_exploration():
    """Demo 5: Interactive Exploration"""
    print("🔍 Demo 5: Interactive Exploration")
    print("---------------------------------")

    print("Exploring different n values for various applications:\n")

    # Best for visual art
    print("📸 Best for Visual Art:")
    for n in [7, 10, 13]:
        artwork = generate_artwork(n, GridConfig(16, 8))
        symmetry = calculate_symmetry_metrics(artwork.grid)
        print(f"F{n}: {artwork.analysis['black_percentage']:.1f}% black, {symmetry['horizontal_symmetry']:.1%} horizontal symmetry")

    print("\n🎼 Best for Music:")
    for n in [8, 11, 14]:
        sequence = generate_music_sequence(n, MusicConfig(60, 1, 24, 48, 72))
        print(f"F{n}: {sequence.analysis['note_range']} semitone range, {sequence.analysis['unique_notes']} unique notes, {sequence.analysis['direction_changes']} direction changes")

    print("\n📊 Pattern Analysis:")
    for n in [9, 12, 15]:
        analysis = analyze_fibonacci_word(n)
        print(f"F{n}: Entropy={analysis.entropy:.3f}, Complexity={analysis.complexity:.3f}, Self-similarity={analysis.self_similarity:.3f}")

    print("\n")


def demo_export_and_applications():
    """Demo 6: Export and Practical Applications"""
    print("💾 Demo 6: Export and Practical Applications")
    print("---------------------------------------------")

    n = 9
    config = MusicConfig(62, 1, 16, 48, 76)

    sequence = generate_music_sequence(n, config)

    print("MIDI Export Format:")
    print(export_to_midi_string(sequence))

    print("\nPractical Applications:")
    print("🎨 Visual Arts:")
    print("- Textile patterns and fabric design")
    print("- Architectural tile patterns")
    print("- Digital art and generative design")
    print("- Logo and branding patterns")

    print("\n🎵 Musical Applications:")
    print("- Algorithmic composition")
    print("- Background music generation")
    print("- Rhythmic pattern creation")
    print("- Melodic development tools")

    print("\n🔬 Scientific/Mathematical:")
    print("- Pattern recognition research")
    print("- Complexity theory studies")
    print("- Fractal and self-similarity analysis")
    print("- Educational demonstrations")

    print("\n💡 Key Insights:")
    print("- The absence of \"00\" and \"111\" creates balanced patterns")
    print("- Self-similar properties create fractal-like structures")
    print("- Non-repetitive but highly structured sequences")
    print("- Scalable patterns work at different sizes")
    print("- Natural aesthetic appeal from mathematical properties")


def run_all_demos():
    """Run all demos"""
    print("🎨 Fibonacci Words in Art and Music 🎵")
    print("======================================\n")

    try:
        demo_fibonacci_words()
        demo_visual_art()
        demo_music_generation()
        demo_comprehensive_analysis()
        demo_interactive_exploration()
        demo_export_and_applications()

        print("✅ All demos completed!")
        print("\nTo experiment further:")
        print("- Modify the n values in each demo")
        print("- Adjust grid sizes for visual art")
        print("- Change musical parameters (start note, step size)")
        print("- Create your own analysis functions")
        print("- Export results to files or other formats")
        print("\nGenerated files:")
        print("- fibonacci_art_f10.png (visual art)")
        print("- fibonacci_music_f8.mid (MIDI file)")

    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please install required packages:")
        print("pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ Error running demos: {e}")
        print("Please check your installation and try again.")


def interactive_mode():
    """Interactive mode for experimentation"""
    print("🔬 Interactive Fibonacci Words Explorer")
    print("=====================================")
    print("Enter commands to explore Fibonacci words")
    print("Commands:")
    print("  fib <n>           - Generate Fibonacci word F<n>")
    print("  art <n> <w> <h>   - Create visual art (width x height)")
    print("  music <n> <len>   - Generate music sequence")
    print("  analyze <n>       - Analyze Fibonacci word")
    print("  compare <n1> <n2> - Compare two Fibonacci words")
    print("  help              - Show this help")
    print("  quit              - Exit interactive mode")

    while True:
        try:
            command = input("\n> ").strip().lower()

            if command == 'quit':
                break
            elif command == 'help':
                interactive_mode.__doc__
            elif command.startswith('fib '):
                n = int(command.split()[1])
                fib_word = generate_fibonacci_word(n)
                print(f"F{n}: {fib_word.word}")
                print(f"Length: {fib_word.length}")
                print(f"Valid: {validate_fibonacci_word(fib_word.word)}")
            elif command.startswith('art '):
                parts = command.split()
                n, w, h = int(parts[1]), int(parts[2]), int(parts[3])
                artwork = generate_artwork(n, GridConfig(w, h))
                print(f"Generated {w}x{h} artwork from F{n}")
                print(f"Black: {artwork.analysis['black_percentage']:.1f}%, White: {artwork.analysis['white_percentage']:.1f}%")
                save_artwork_as_image(artwork, f"fibonacci_art_f{n}_w{w}_h{h}.png")
                print(f"Saved as fibonacci_art_f{n}_w{w}_h{h}.png")
            elif command.startswith('music '):
                parts = command.split()
                n, seq_len = int(parts[1]), int(parts[2])
                config = MusicConfig(60, 2, seq_len, 48, 84)
                sequence = generate_music_sequence(n, config)
                print(f"Generated {seq_len}-note sequence from F{n}")
                print(f"Range: {sequence.analysis['note_range']} semitones")
                print(f"Unique notes: {sequence.analysis['unique_notes']}")
                export_to_midi(sequence, f"fibonacci_music_f{n}_len{seq_len}.mid")
                print(f"Saved as fibonacci_music_f{n}_len{seq_len}.mid")
            elif command.startswith('analyze '):
                n = int(command.split()[1])
                analysis = analyze_fibonacci_word(n)
                print(f"Analysis of F{n}:")
                print(f"Entropy: {analysis.entropy:.4f}")
                print(f"Complexity: {analysis.complexity:.4f}")
                print(f"Self-similarity: {analysis.self_similarity:.4f}")
                print(f"Visual score: {analysis.artistic_assessment['visual']['structure_score']:.2f}")
                print(f"Musical score: {analysis.artistic_assessment['musical']['melodic_potential']:.2f}")
            elif command.startswith('compare '):
                parts = command.split()
                n1, n2 = int(parts[1]), int(parts[2])
                comparison = compare_fibonacci_words([n1, n2])
                print(f"Comparison F{n1} vs F{n2}:")
                for word in comparison['words']:
                    print(f"F{word.n}: Entropy={word.entropy:.3f}, Visual={word.artistic_assessment['visual']['structure_score']:.2f}")
            else:
                print("Unknown command. Type 'help' for available commands.")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "interactive":
        interactive_mode()
    else:
        run_all_demos()