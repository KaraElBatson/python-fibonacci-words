"""
Advanced analysis tools for Fibonacci words and their artistic applications
"""

from typing import Dict, List, NamedTuple, Tuple
import numpy as np
import re
from scipy import stats

from .fibonacci import generate_fibonacci_word, count_patterns, validate_fibonacci_word
from .visual_art import generate_artwork, calculate_symmetry_metrics
from .music import generate_music_sequence


class ComprehensiveAnalysis(NamedTuple):
    n: int
    word: str
    length: int
    validation: Dict[str, bool]
    statistics: Dict[str, float]
    patterns: Dict[str, int]
    entropy: float
    complexity: float
    self_similarity: float
    artistic_assessment: Dict[str, Dict[str, float]]


def analyze_fibonacci_word(n: int) -> ComprehensiveAnalysis:
    """
    Perform comprehensive analysis of a Fibonacci word.
    """
    fib_word = generate_fibonacci_word(n)
    word = fib_word.word

    # Basic validation
    validation = {
        'is_valid': validate_fibonacci_word(word),
        'has_00': '00' in word,
        'has_111': '111' in word
    }

    # Basic statistics
    zero_count = word.count('0')
    one_count = word.count('1')
    total = len(word)

    statistics = {
        'zero_count': zero_count,
        'one_count': one_count,
        'zero_ratio': zero_count / total if total > 0 else 0,
        'one_ratio': one_count / total if total > 0 else 0
    }

    # Pattern analysis
    patterns = count_patterns(word)

    # Calculate entropy (information content)
    entropy = calculate_entropy(word)

    # Calculate complexity measures
    complexity = calculate_complexity(word)

    # Calculate self-similarity
    self_similarity = calculate_self_similarity(word)

    # Artistic assessment
    artistic_assessment = assess_artistic_potential(word, n)

    return ComprehensiveAnalysis(
        n=n,
        word=word,
        length=len(word),
        validation=validation,
        statistics=statistics,
        patterns=patterns,
        entropy=entropy,
        complexity=complexity,
        self_similarity=self_similarity,
        artistic_assessment=artistic_assessment
    )


def calculate_entropy(word: str) -> float:
    """
    Calculate Shannon entropy of the word.
    """
    if not word:
        return 0.0

    zero_count = word.count('0')
    one_count = word.count('1')
    total = len(word)

    p0 = zero_count / total
    p1 = one_count / total

    entropy = 0.0
    if p0 > 0:
        entropy -= p0 * np.log2(p0)
    if p1 > 0:
        entropy -= p1 * np.log2(p1)

    return entropy


def calculate_complexity(word: str) -> float:
    """
    Calculate complexity using Lempel-Ziv complexity approximation.
    """
    if not word:
        return 0.0

    complexity = 1
    i = 0

    while i < len(word):
        l = 1
        while i + l <= len(word):
            subsequence = word[i:i+l]
            prefix = word[:i+l-1]

            if subsequence[:-1] in prefix:
                l += 1
            else:
                break

        complexity += 1
        i += l - 1

    return complexity / len(word)


def calculate_self_similarity(word: str) -> float:
    """
    Calculate self-similarity using autocorrelation.
    """
    if len(word) <= 1:
        return 1.0

    total_similarity = 0.0
    comparisons = 0

    for lag in range(1, min(len(word), 50)):
        matches = 0
        max_comparisons = len(word) - lag

        for i in range(max_comparisons):
            if word[i] == word[i + lag]:
                matches += 1

        total_similarity += matches / max_comparisons
        comparisons += 1

    return total_similarity / comparisons if comparisons > 0 else 0.0


def assess_artistic_potential(word: str, n: int) -> Dict[str, Dict[str, float]]:
    """
    Assess artistic potential of the word.
    """
    patterns = count_patterns(word)

    # Visual assessment
    visual_structure_score = calculate_visual_structure_score(patterns, len(word))
    visual_randomness_score = calculate_visual_randomness_score(patterns, len(word))
    visual_symmetry_score = calculate_visual_symmetry_score(word)

    # Musical assessment
    musical_melodic_score = calculate_musical_melodic_score(patterns, len(word))
    musical_rhythmic_score = calculate_musical_rhythmic_score(patterns)
    musical_harmonic_score = calculate_muscular_harmonic_score(patterns)

    return {
        'visual': {
            'structure_score': visual_structure_score,
            'randomness_score': visual_randomness_score,
            'symmetry_potential': visual_symmetry_score
        },
        'musical': {
            'melodic_potential': musical_melodic_score,
            'rhythmic_potential': musical_rhythmic_score,
            'harmonic_potential': musical_harmonic_score
        }
    }


def calculate_visual_structure_score(patterns: Dict[str, int], length: int) -> float:
    """
    Calculate visual structure score based on patterns.
    """
    total_pairs = patterns.get('01', 0) + patterns.get('10', 0) + patterns.get('00', 0) + patterns.get('11', 0)
    alternating_ratio = (patterns.get('01', 0) + patterns.get('10', 0)) / total_pairs if total_pairs > 0 else 0

    # Higher structure score for balanced alternation
    return min(alternating_ratio * 2, 1.0)


def calculate_visual_randomness_score(patterns: Dict[str, int], length: int) -> float:
    """
    Calculate visual randomness score.
    """
    # Check for uniformity of pattern distribution
    pattern_values = [count for count in patterns.values() if count > 0]
    if not pattern_values:
        return 0.0

    mean = np.mean(pattern_values)
    variance = np.var(pattern_values)

    # Higher variance = more randomness
    return min(variance / (mean * mean), 1.0)


def calculate_visual_symmetry_score(word: str) -> float:
    """
    Calculate visual symmetry score.
    """
    symmetry_score = 0.0

    # Check for various symmetries
    half = len(word) // 2

    # Check palindrome-like properties
    forward_matches = 0
    for i in range(half):
        if word[i] == word[len(word) - 1 - i]:
            forward_matches += 1

    symmetry_score += forward_matches / half if half > 0 else 0

    # Check for repetition patterns
    for period in range(2, min(half, 10)):
        matches = 0
        for i in range(len(word) - period):
            if word[i] == word[i + period]:
                matches += 1

        if matches / (len(word) - period) > 0.7:
            symmetry_score += 0.3

    return min(symmetry_score, 1.0)


def calculate_musical_melodic_score(patterns: Dict[str, int], length: int) -> float:
    """
    Calculate musical melodic score.
    """
    total_pairs = patterns.get('01', 0) + patterns.get('10', 0) + patterns.get('00', 0) + patterns.get('11', 0)
    direction_changes = patterns.get('01', 0) + patterns.get('10', 0)

    # Good melodies have balanced direction changes
    return min(direction_changes / total_pairs * 2, 1.0) if total_pairs > 0 else 0.0


def calculate_musical_rhythmic_score(patterns: Dict[str, int]) -> float:
    """
    Calculate musical rhythmic score.
    """
    # Look for rhythmic patterns in longer sequences
    triple_patterns = [key for key in patterns.keys() if len(key) == 3]
    pattern_diversity = len(triple_patterns)

    return min(pattern_diversity / 8, 1.0)  # Normalize to 0-1


def calculate_muscular_harmonic_score(patterns: Dict[str, int]) -> float:
    """
    Calculate musical harmonic score.
    """
    # Harmonic potential relates to interval patterns
    intervals = patterns.get('01', 0) + patterns.get('10', 0)
    repetitions = patterns.get('00', 0) + patterns.get('11', 0)

    # Balance between motion and stability
    total = intervals + repetitions
    if total == 0:
        return 0.0

    balance = 1.0 - abs(intervals - repetitions) / total
    return balance


def compare_fibonacci_words(n_values: List[int]) -> Dict:
    """
    Compare multiple Fibonacci words.
    """
    words = [analyze_fibonacci_word(n) for n in n_values]

    # Analyze trends
    entropy_values = [w.entropy for w in words]
    complexity_values = [w.complexity for w in words]
    structure_values = [w.artistic_assessment['visual']['structure_score'] for w in words]

    trends = {
        'entropy_trend': calculate_trend(entropy_values),
        'complexity_trend': calculate_trend(complexity_values),
        'structure_trend': calculate_trend(structure_values)
    }

    # Generate recommendations
    recommendations = generate_recommendations(words, trends)

    return {
        'words': words,
        'trends': trends,
        'recommendations': recommendations
    }


def calculate_trend(values: List[float]) -> str:
    """
    Calculate trend direction.
    """
    if len(values) < 2:
        return 'stable'

    increases = sum(1 for i in range(1, len(values)) if values[i] > values[i-1])
    decreases = sum(1 for i in range(1, len(values)) if values[i] < values[i-1])

    if increases > decreases:
        return 'increasing'
    elif decreases > increases:
        return 'decreasing'
    else:
        return 'stable'


def generate_recommendations(words: List[ComprehensiveAnalysis], trends: Dict) -> List[str]:
    """
    Generate recommendations based on analysis.
    """
    recommendations = []

    avg_entropy = np.mean([w.entropy for w in words])
    avg_complexity = np.mean([w.complexity for w in words])

    if avg_entropy > 0.8:
        recommendations.append("High entropy suggests good randomness for visual art applications")

    if avg_complexity > 0.6:
        recommendations.append("High complexity indicates interesting melodic potential")

    if trends['entropy_trend'] == 'increasing':
        recommendations.append("Entropy increases with n, suggesting larger n values for more random-looking art")

    if trends['structure_trend'] == 'decreasing':
        recommendations.append("Structure decreases with n, suggesting smaller n values for more organized patterns")

    # Find best n for different applications
    best_visual = max(words, key=lambda w: w.artistic_assessment['visual']['structure_score'])
    best_musical = max(words, key=lambda w: w.artistic_assessment['musical']['melodic_potential'])

    recommendations.append(f"F{best_visual.n} shows highest visual structure score")
    recommendations.append(f"F{best_musical.n} shows highest musical melodic potential")

    return recommendations


def fractal_dimension_analysis(word: str) -> Dict[str, float]:
    """
    Analyze fractal properties of the word.
    """
    if not word:
        return {'box_counting_dim': 0.0, 'correlation_dim': 0.0}

    # Convert to numerical array
    numerical = np.array([int(c) for c in word])

    # Box counting dimension
    box_dims = []
    for box_size in [1, 2, 4, 8, 16]:
        if len(word) >= box_size:
            # Count how many boxes contain at least one '1'
            boxes = set()
            for i in range(0, len(word) - box_size + 1, box_size):
                segment = word[i:i+box_size]
                if '1' in segment:
                    boxes.add(i // box_size)
            box_dims.append(len(boxes))

    if len(box_dims) > 1:
        box_sizes = [1, 2, 4, 8, 16][:len(box_dims)]
        # Fit log(N) vs log(1/s)
        log_n = np.log(box_dims)
        log_inv_s = np.log([1/s for s in box_sizes])
        slope, _, _, _, _ = stats.linregress(log_inv_s, log_n)
        box_counting_dim = slope
    else:
        box_counting_dim = 0.0

    return {
        'box_counting_dim': box_counting_dim,
        'correlation_dim': 0.0  # Simplified for this implementation
    }


def statistical_analysis(word: str) -> Dict[str, float]:
    """
    Perform statistical analysis of the word.
    """
    numerical = np.array([int(c) for c in word])

    return {
        'mean': np.mean(numerical),
        'std': np.std(numerical),
        'variance': np.var(numerical),
        'skewness': stats.skew(numerical),
        'kurtosis': stats.kurtosis(numerical),
        'autocorrelation_lag1': np.corrcoef(numerical[:-1], numerical[1:])[0, 1] if len(numerical) > 1 else 0.0
    }


def pattern_complexity_analysis(word: str) -> Dict[str, float]:
    """
    Analyze pattern complexity.
    """
    patterns = count_patterns(word)

    # Calculate pattern diversity
    total_patterns = sum(patterns.values())
    pattern_entropy = 0.0

    for count in patterns.values():
        if count > 0:
            p = count / total_patterns
            pattern_entropy -= p * np.log2(p)

    # Calculate pattern concentration
    max_pattern_count = max(patterns.values()) if patterns else 0
    concentration = max_pattern_count / total_patterns if total_patterns > 0 else 0.0

    return {
        'pattern_entropy': pattern_entropy,
        'pattern_concentration': concentration,
        'pattern_diversity': len([p for p in patterns.values() if p > 0]),
        'unique_pattern_ratio': len([p for p in patterns.values() if p > 0]) / len(patterns) if patterns else 0.0
    }


def comprehensive_artistic_analysis(n: int) -> Dict:
    """
    Perform comprehensive artistic analysis.
    """
    # Basic analysis
    basic_analysis = analyze_fibonacci_word(n)

    # Additional analyses
    fractal_analysis = fractal_dimension_analysis(basic_analysis.word)
    statistical = statistical_analysis(basic_analysis.word)
    pattern_complexity = pattern_complexity_analysis(basic_analysis.word)

    # Generate actual artworks and music for analysis
    from .visual_art import GridConfig
    artwork = generate_artwork(n, GridConfig(20, 10))
    symmetry = calculate_symmetry_metrics(artwork.grid)

    from .music import MusicConfig
    music_config = MusicConfig(60, 2, 32, 48, 84)
    music_sequence = generate_music_sequence(n, music_config)

    return {
        'basic_analysis': basic_analysis,
        'fractal_analysis': fractal_analysis,
        'statistical_analysis': statistical,
        'pattern_complexity': pattern_complexity,
        'visual_analysis': {
            'symmetry_metrics': symmetry,
            'artwork_analysis': artwork.analysis
        },
        'musical_analysis': music_sequence.analysis
    }


if __name__ == "__main__":
    # Demo
    print("Comprehensive Analysis Demo")
    print("=" * 40)

    # Analyze a few Fibonacci words
    n_values = [6, 8, 10, 12]
    comparison = compare_fibonacci_words(n_values)

    print(f"\nAnalysis for n values: {n_values}")
    print(f"{'n':<4} {'Length':<8} {'Entropy':<10} {'Complexity':<12} {'Visual':<8} {'Musical':<8}")
    print("-" * 60)

    for word_analysis in comparison['words']:
        print(f"{word_analysis.n:<4} {word_analysis.length:<8} {word_analysis.entropy:<10.3f} "
              f"{word_analysis.complexity:<12.3f} {word_analysis.artistic_assessment['visual']['structure_score']:<8.2f} "
              f"{word_analysis.artistic_assessment['musical']['melodic_potential']:<8.2f}")

    print(f"\nTrends:")
    for trend_name, trend_value in comparison['trends'].items():
        print(f"  {trend_name}: {trend_value}")

    print(f"\nRecommendations:")
    for rec in comparison['recommendations']:
        print(f"  - {rec}")

    # Detailed analysis for one word
    print(f"\nDetailed analysis for F10:")
    detailed = comprehensive_artistic_analysis(10)
    print(f"  Fractal dimension: {detailed['fractal_analysis']['box_counting_dim']:.3f}")
    print(f"  Statistical skewness: {detailed['statistical_analysis']['skewness']:.3f}")
    print(f"  Pattern entropy: {detailed['pattern_complexity']['pattern_entropy']:.3f}")
    print(f"  Visual symmetry: {detailed['visual_analysis']['symmetry_metrics']['horizontal_symmetry']:.3f}")
    print(f"  Musical note range: {detailed['musical_analysis']['note_range']} semitones")