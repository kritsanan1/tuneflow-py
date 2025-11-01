"""
Isan Music Theory Module

Defines scales, modes, rhythmic patterns, and musical characteristics
of traditional Isan music for use in the fusion engine.
"""

from typing import List, Dict, Tuple
from enum import Enum


class IsanScale(Enum):
    """Traditional Isan musical scales"""
    PENTATONIC_MAJOR = [0, 2, 4, 7, 9]  # C-D-E-G-A
    PENTATONIC_MINOR = [0, 3, 5, 7, 10]  # C-Eb-F-G-Bb
    HEPTATONIC = [0, 2, 4, 5, 7, 9, 11]  # C major scale
    PHIN_MODE = [0, 2, 3, 7, 9]  # Unique Phin tuning
    KHAEN_MODE = [0, 2, 4, 7, 9, 11]  # Khaen characteristic scale


class RhythmicPattern(Enum):
    """Traditional Isan rhythmic patterns"""
    SIX_EIGHT = "6/8"  # Common in Mor Lam
    TWO_FOUR = "2/4"  # Traditional dance rhythm
    FOUR_FOUR = "4/4"  # Modern fusion
    SYNCOPATED = "syncopated"  # Off-beat emphasis


class IsanMusicTheory:
    """
    Core music theory for Isan traditional music.
    Provides scales, patterns, and characteristics for fusion.
    """
    
    # Phin (พิณ) characteristics
    PHIN_CHARACTERISTICS = {
        'tuning': 'Open tuning, often in fourths',
        'range': (40, 76),  # MIDI note range (E2 to E5)
        'technique': 'Plucking with ornamentation',
        'ornaments': ['bend', 'slide', 'hammer-on', 'pull-off'],
        'typical_tempo': (80, 120),  # BPM range
        'expression': 'melodic, storytelling, emotional'
    }
    
    # Khaen (แคน) characteristics
    KHAEN_CHARACTERISTICS = {
        'tuning': 'Free reed, drone-based',
        'range': (48, 84),  # MIDI note range (C3 to C6)
        'technique': 'Continuous breath, polyphonic',
        'playing_style': 'drone + melody simultaneously',
        'typical_tempo': (90, 140),  # BPM range
        'expression': 'hypnotic, rhythmic, communal'
    }
    
    # Mor Lam (หมอลำ) vocal characteristics
    MOR_LAM_CHARACTERISTICS = {
        'style': 'Talk-singing, rhythmic speech',
        'range': (55, 79),  # MIDI note range (G3 to G5)
        'technique': 'Syllabic, percussive delivery',
        'rhythm': 'Fast-paced, syncopated',
        'typical_tempo': (120, 160),  # BPM range
        'expression': 'narrative, witty, improvisational'
    }
    
    @staticmethod
    def get_scale_notes(scale: IsanScale, root_note: int = 60) -> List[int]:
        """
        Get MIDI notes for a given Isan scale starting from root note.
        
        Args:
            scale: The Isan scale to use
            root_note: MIDI note number for the root (default: 60 = C4)
            
        Returns:
            List of MIDI note numbers in the scale
        """
        intervals = scale.value
        return [root_note + interval for interval in intervals]
    
    @staticmethod
    def get_scale_across_octaves(scale: IsanScale, root_note: int = 60, 
                                 octaves: int = 3) -> List[int]:
        """
        Get scale notes across multiple octaves.
        
        Args:
            scale: The Isan scale to use
            root_note: MIDI note number for the root
            octaves: Number of octaves to generate
            
        Returns:
            List of MIDI note numbers across octaves
        """
        notes = []
        for octave in range(octaves):
            octave_root = root_note + (octave * 12)
            notes.extend(IsanMusicTheory.get_scale_notes(scale, octave_root))
        return sorted(set(notes))
    
    @staticmethod
    def quantize_to_scale(midi_note: int, scale: IsanScale, 
                         root_note: int = 60) -> int:
        """
        Quantize a MIDI note to the nearest note in the given scale.
        
        Args:
            midi_note: The MIDI note to quantize
            scale: The target Isan scale
            root_note: The root note of the scale
            
        Returns:
            Quantized MIDI note number
        """
        # Get scale notes across multiple octaves
        scale_notes = IsanMusicTheory.get_scale_across_octaves(
            scale, root_note - 24, 5
        )
        
        # Find closest note in scale
        closest_note = min(scale_notes, key=lambda x: abs(x - midi_note))
        return closest_note
    
    @staticmethod
    def get_rhythmic_pattern(pattern: RhythmicPattern, 
                           measures: int = 4) -> Dict[str, any]:
        """
        Get rhythmic pattern information for composition.
        
        Args:
            pattern: The rhythmic pattern to use
            measures: Number of measures to generate
            
        Returns:
            Dictionary with pattern information
        """
        patterns = {
            RhythmicPattern.SIX_EIGHT: {
                'time_signature': (6, 8),
                'emphasis': [0, 3],  # Strong beats
                'subdivisions': 6,
                'character': 'flowing, dance-like'
            },
            RhythmicPattern.TWO_FOUR: {
                'time_signature': (2, 4),
                'emphasis': [0],  # Strong on 1
                'subdivisions': 2,
                'character': 'march-like, energetic'
            },
            RhythmicPattern.FOUR_FOUR: {
                'time_signature': (4, 4),
                'emphasis': [0, 2],  # Strong on 1 and 3
                'subdivisions': 4,
                'character': 'modern, steady'
            },
            RhythmicPattern.SYNCOPATED: {
                'time_signature': (4, 4),
                'emphasis': [1, 3],  # Off-beat emphasis
                'subdivisions': 8,
                'character': 'lively, unexpected'
            }
        }
        
        return patterns.get(pattern, patterns[RhythmicPattern.FOUR_FOUR])
    
    @staticmethod
    def get_ornament_pattern(ornament_type: str) -> Dict[str, any]:
        """
        Get ornamentation pattern for Isan instruments.
        
        Args:
            ornament_type: Type of ornament ('bend', 'slide', etc.)
            
        Returns:
            Dictionary with ornament characteristics
        """
        ornaments = {
            'bend': {
                'duration': 0.25,  # Quarter note
                'pitch_change': 2,  # Whole step
                'velocity_curve': 'crescendo'
            },
            'slide': {
                'duration': 0.5,  # Half note
                'pitch_change': 'chromatic',
                'velocity_curve': 'constant'
            },
            'hammer-on': {
                'duration': 0.125,  # Eighth note
                'attack': 'soft',
                'velocity_curve': 'sudden'
            },
            'pull-off': {
                'duration': 0.125,  # Eighth note
                'attack': 'accent',
                'velocity_curve': 'decay'
            },
            'vibrato': {
                'rate': 5,  # Hz
                'depth': 50,  # cents
                'waveform': 'sine'
            }
        }
        
        return ornaments.get(ornament_type, {})
    
    @staticmethod
    def analyze_mood_characteristics(mood: str) -> Dict[str, any]:
        """
        Get musical characteristics for different moods in Isan context.
        
        Args:
            mood: The desired mood ('happy', 'melancholic', 'festive', 'dreamy')
            
        Returns:
            Dictionary with mood-specific musical parameters
        """
        mood_params = {
            'happy': {
                'tempo_range': (120, 140),
                'scale': IsanScale.PENTATONIC_MAJOR,
                'rhythm': RhythmicPattern.TWO_FOUR,
                'dynamics': 'forte',
                'articulation': 'staccato'
            },
            'melancholic': {
                'tempo_range': (60, 80),
                'scale': IsanScale.PENTATONIC_MINOR,
                'rhythm': RhythmicPattern.SIX_EIGHT,
                'dynamics': 'piano',
                'articulation': 'legato'
            },
            'festive': {
                'tempo_range': (140, 160),
                'scale': IsanScale.KHAEN_MODE,
                'rhythm': RhythmicPattern.SYNCOPATED,
                'dynamics': 'fortissimo',
                'articulation': 'marcato'
            },
            'dreamy': {
                'tempo_range': (70, 90),
                'scale': IsanScale.PHIN_MODE,
                'rhythm': RhythmicPattern.FOUR_FOUR,
                'dynamics': 'mezzo-piano',
                'articulation': 'legato'
            }
        }
        
        return mood_params.get(mood.lower(), mood_params['happy'])
