"""
Music generation from Fibonacci words
"""

from typing import Dict, List, NamedTuple, Optional
import numpy as np
from midiutil import MIDIFile
import matplotlib.pyplot as plt
import re

from .fibonacci import get_fibonacci_word_prefix, word_to_binary_array


class MusicConfig(NamedTuple):
    start_note: int  # MIDI note number (60 = Middle C)
    step_size: int   # Semitones to step up/down
    sequence_length: int
    min_note: int    # Minimum MIDI note number
    max_note: int    # Maximum MIDI note number


class NoteEvent(NamedTuple):
    note: int
    time: float
    duration: float
    velocity: int


class MusicSequence(NamedTuple):
    notes: List[int]
    midi_notes: List[NoteEvent]
    config: MusicConfig
    fib_word_data: object
    analysis: Dict


def generate_music_sequence(n: int, config: MusicConfig) -> MusicSequence:
    """
    Generate a music sequence from Fibonacci word.
    0 = step down, 1 = step up
    """
    fib_word = get_fibonacci_word_prefix(n, config.sequence_length)
    binary_array = word_to_binary_array(fib_word)

    # Generate note sequence
    notes = [config.start_note]
    current_note = config.start_note

    for bit in binary_array:
        step = config.step_size if bit == 1 else -config.step_size
        new_note = current_note + step

        # Keep notes within bounds
        if config.min_note <= new_note <= config.max_note:
            current_note = new_note
        else:
            # Reverse direction if we hit a boundary
            current_note = current_note - step

        notes.append(current_note)

    # Convert to MIDI events
    midi_notes = []
    for i, note in enumerate(notes):
        midi_notes.append(NoteEvent(
            note=note,
            time=i * 0.5,  # Quarter notes
            duration=0.4,  # Slightly shorter than time for legato effect
            velocity=80    # Medium velocity
        ))

    # Analyze the sequence
    analysis = analyze_music_sequence(notes, binary_array)

    return MusicSequence(
        notes=notes,
        midi_notes=midi_notes,
        config=config,
        fib_word_data={'n': n, 'prefix': fib_word, 'length': len(fib_word)},
        analysis=analysis
    )


def analyze_music_sequence(notes: List[int], binary_array: List[int]) -> Dict:
    """
    Analyze the music sequence.
    """
    # Calculate note range
    min_note = min(notes)
    max_note = max(notes)
    note_range = max_note - min_note

    # Count unique notes
    unique_notes = len(set(notes))

    # Calculate intervals
    intervals = [notes[i] - notes[i-1] for i in range(1, len(notes))]

    # Count direction changes
    direction_changes = 0
    for i in range(2, len(notes)):
        prev_interval = notes[i-1] - notes[i-2]
        curr_interval = notes[i] - notes[i-1]
        if np.sign(prev_interval) != np.sign(curr_interval):
            direction_changes += 1

    # Analyze melodic patterns
    patterns = {}

    # Count interval patterns
    for i in range(len(intervals) - 1):
        pattern = f"{intervals[i]},{intervals[i+1]}"
        patterns[pattern] = patterns.get(pattern, 0) + 1

    # Count melodic contours
    for i in range(len(binary_array) - 2):
        contour = ''.join(map(str, binary_array[i:i+3]))
        patterns[f"contour_{contour}"] = patterns.get(f"contour_{contour}", 0) + 1

    return {
        'note_range': note_range,
        'unique_notes': unique_notes,
        'intervals': intervals,
        'direction_changes': direction_changes,
        'patterns': patterns
    }


def midi_to_note_name(midi_note: int) -> str:
    """
    Convert MIDI note numbers to note names.
    """
    note_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    octave = (midi_note // 12) - 1
    note_name = note_names[midi_note % 12]
    return f"{note_name}{octave}"


def generate_random_comparison(n: int, config: MusicConfig) -> Dict:
    """
    Generate a comparison with random sequence.
    """
    fibonacci = generate_music_sequence(n, config)

    # Generate random binary sequence of same length
    random_binary = [np.random.randint(0, 2) for _ in range(config.sequence_length)]

    # Generate random note sequence
    random_notes = [config.start_note]
    current_note = config.start_note

    for bit in random_binary:
        step = config.step_size if bit == 1 else -config.step_size
        new_note = current_note + step

        if config.min_note <= new_note <= config.max_note:
            current_note = new_note
        else:
            current_note = current_note - step

        random_notes.append(current_note)

    random_midi_notes = []
    for i, note in enumerate(random_notes):
        random_midi_notes.append(NoteEvent(
            note=note,
            time=i * 0.5,
            duration=0.4,
            velocity=80
        ))

    random_analysis = analyze_music_sequence(random_notes, random_binary)

    random = MusicSequence(
        notes=random_notes,
        midi_notes=random_midi_notes,
        config=config,
        fib_word_data={'n': n, 'prefix': ''.join(map(str, random_binary)), 'length': len(random_binary)},
        analysis=random_analysis
    )

    # Calculate comparison metrics
    comparison = {
        'range_difference': abs(fibonacci.analysis['note_range'] - random.analysis['note_range']),
        'unique_notes_difference': abs(fibonacci.analysis['unique_notes'] - random.analysis['unique_notes']),
        'direction_change_difference': abs(fibonacci.analysis['direction_changes'] - random.analysis['direction_changes']),
        'pattern_diversity': {
            'fibonacci': len(fibonacci.analysis['patterns']),
            'random': len(random.analysis['patterns'])
        }
    }

    return {'fibonacci': fibonacci, 'random': random, 'comparison': comparison}


def export_to_midi(sequence: MusicSequence, filename: str) -> None:
    """
    Export sequence as MIDI file.
    """
    midi = MIDIFile(1)  # One track
    track = 0
    time = 0

    midi.addTrackName(track, time, "Fibonacci Word Melody")
    midi.addTempo(track, time, 120)  # 120 BPM

    for event in sequence.midi_notes:
        midi.addNote(
            track,
            0,  # Channel
            event.note,
            event.time,
            event.duration,
            event.velocity
        )

    with open(filename, "wb") as output_file:
        midi.writeFile(output_file)


def export_to_midi_string(sequence: MusicSequence) -> str:
    """
    Export sequence as MIDI-style string representation.
    """
    lines = []

    lines.append(f"MIDI Sequence from Fibonacci Word F{sequence.fib_word_data['n']}")
    lines.append(f"Fibonacci prefix: {sequence.fib_word_data['prefix']}")
    lines.append(f"Sequence length: {len(sequence.notes)} notes")
    lines.append('')
    lines.append('Note Timeline:')
    lines.append('Time\tNote\tNote Name\tDuration\tVelocity')

    for event in sequence.midi_notes[:16]:  # Show first 16 notes
        note_name = midi_to_note_name(event.note)
        lines.append(f"{event.time:.1f}\t{event.note}\t{note_name}\t{event.duration}\t{event.velocity}")

    lines.append('')
    lines.append('Analysis:')
    lines.append(f"Note range: {sequence.analysis['note_range']} semitones")
    lines.append(f"Unique notes: {sequence.analysis['unique_notes']}")
    lines.append(f"Direction changes: {sequence.analysis['direction_changes']}")
    lines.append(f"Intervals: [{', '.join(map(str, sequence.analysis['intervals'][:10]))}]...")

    return '\n'.join(lines)


def visualize_melody(notes: List[int], title: str = "Melody Visualization") -> None:
    """
    Create a visualization of the melody.
    """
    plt.figure(figsize=(12, 6))

    # Create time array
    time_points = np.arange(len(notes))

    # Plot the melody
    plt.plot(time_points, notes, 'b-o', linewidth=2, markersize=4)

    # Add note names for important points
    for i in range(0, len(notes), max(1, len(notes) // 10)):
        note_name = midi_to_note_name(notes[i])
        plt.annotate(note_name, (i, notes[i]), textcoords="offset points",
                    xytext=(0,10), ha='center', fontsize=8)

    plt.xlabel('Time (quarter notes)')
    plt.ylabel('MIDI Note Number')
    plt.title(title)
    plt.grid(True, alpha=0.3)

    # Set y-axis to show note names
    min_note = min(notes)
    max_note = max(notes)
    y_ticks = np.arange(min_note, max_note + 1, 2)
    y_labels = [midi_to_note_name(note) for note in y_ticks]
    plt.yticks(y_ticks, y_labels)

    plt.tight_layout()
    plt.show()


def plot_melody_comparison(comparison_data: Dict, save_path: Optional[str] = None) -> None:
    """
    Plot comparison between Fibonacci and random sequences.
    """
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

    fibonacci = comparison_data['fibonacci']
    random = comparison_data['random']

    # Plot melodies
    time_points = np.arange(len(fibonacci.notes))
    ax1.plot(time_points, fibonacci.notes, 'b-', linewidth=2, label='Fibonacci')
    ax1.plot(time_points, random.notes, 'r--', linewidth=2, label='Random')
    ax1.set_xlabel('Time (quarter notes)')
    ax1.set_ylabel('MIDI Note Number')
    ax1.set_title('Melody Comparison')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Plot intervals
    fib_intervals = fibonacci.analysis['intervals']
    rand_intervals = random.analysis['intervals']
    interval_time = np.arange(len(fib_intervals))

    ax2.plot(interval_time, fib_intervals, 'b-', linewidth=2, label='Fibonacci')
    ax2.plot(interval_time, rand_intervals, 'r--', linewidth=2, label='Random')
    ax2.set_xlabel('Position')
    ax2.set_ylabel('Interval (semitones)')
    ax2.set_title('Interval Comparison')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # Plot interval distribution
    fib_hist, fib_bins = np.histogram(fib_intervals, bins=20)
    rand_hist, rand_bins = np.histogram(rand_intervals, bins=20)

    ax3.hist(fib_intervals, bins=20, alpha=0.7, label='Fibonacci', color='blue')
    ax3.hist(rand_intervals, bins=20, alpha=0.7, label='Random', color='red')
    ax3.set_xlabel('Interval (semitones)')
    ax3.set_ylabel('Frequency')
    ax3.set_title('Interval Distribution')
    ax3.legend()
    ax3.grid(True, alpha=0.3)

    # Plot direction changes over time
    fib_direction_changes = []
    rand_direction_changes = []

    for i in range(2, len(fibonacci.notes)):
        fib_prev = fibonacci.notes[i-1] - fibonacci.notes[i-2]
        fib_curr = fibonacci.notes[i] - fibonacci.notes[i-1]
        fib_direction_changes.append(1 if np.sign(fib_prev) != np.sign(fib_curr) else 0)

        rand_prev = random.notes[i-1] - random.notes[i-2]
        rand_curr = random.notes[i] - random.notes[i-1]
        rand_direction_changes.append(1 if np.sign(rand_prev) != np.sign(rand_curr) else 0)

    direction_time = np.arange(len(fib_direction_changes))
    ax4.plot(direction_time, np.cumsum(fib_direction_changes), 'b-', linewidth=2, label='Fibonacci')
    ax4.plot(direction_time, np.cumsum(rand_direction_changes), 'r--', linewidth=2, label='Random')
    ax4.set_xlabel('Position')
    ax4.set_ylabel('Cumulative Direction Changes')
    ax4.set_title('Direction Changes')
    ax4.legend()
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()


def create_music_experiments(n_values: List[int], config: MusicConfig) -> Dict[int, Dict]:
    """
    Create music experiments for different n values.
    """
    results = {}

    for n in n_values:
        print(f"Generating music for F{n}...")
        sequence = generate_music_sequence(n, config)
        comparison = generate_random_comparison(n, config)

        results[n] = {
            'sequence': sequence,
            'comparison': comparison
        }

        # Export MIDI file
        export_to_midi(sequence, f"fibonacci_music_f{n}.mid")

    return results


def analyze_music_experiments(results: Dict[int, Dict]) -> Dict:
    """
    Analyze results from music experiments.
    """
    analysis = {
        'n_values': list(results.keys()),
        'note_ranges': [],
        'unique_notes': [],
        'direction_changes': [],
        'pattern_diversity': [],
        'random_differences': []
    }

    for n in sorted(results.keys()):
        sequence = results[n]['sequence']
        comparison = results[n]['comparison']

        analysis['note_ranges'].append(sequence.analysis['note_range'])
        analysis['unique_notes'].append(sequence.analysis['unique_notes'])
        analysis['direction_changes'].append(sequence.analysis['direction_changes'])
        analysis['pattern_diversity'].append(len(sequence.analysis['patterns']))
        analysis['random_differences'].append(comparison['comparison']['range_difference'])

    return analysis


if __name__ == "__main__":
    # Demo
    print("Generating Fibonacci Word Music...")
    config = MusicConfig(60, 2, 32, 48, 84)  # Middle C, whole steps, 32 notes
    sequence = generate_music_sequence(8, config)

    print("First 16 notes:")
    for i, (note, event) in enumerate(zip(sequence.notes[:16], sequence.midi_notes[:16])):
        note_name = midi_to_note_name(note)
        prev_note = sequence.notes[i-1] if i > 0 else note
        interval = note - prev_note
        direction = "↑" if interval > 0 else "↓" if interval < 0 else "→"
        print(f"{i+1:2d}. {note_name} ({note:2d}) {direction} {abs(interval):2d}")

    print(f"\nAnalysis:")
    print(f"Note range: {sequence.analysis['note_range']} semitones")
    print(f"Unique notes: {sequence.analysis['unique_notes']}")
    print(f"Direction changes: {sequence.analysis['direction_changes']}")

    # Export MIDI
    export_to_midi(sequence, "fibonacci_music_f8.mid")
    print(f"\nMIDI file saved as 'fibonacci_music_f8.mid'")

    # Visualize
    visualize_melody(sequence.notes, f"Fibonacci Word F{sequence.fib_word_data['n']} Melody")