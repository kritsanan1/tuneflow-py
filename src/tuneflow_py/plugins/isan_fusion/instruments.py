"""
Isan Traditional Instrument Generators

Generates melodic patterns and characteristics for:
- Phin (พิณ) - Traditional Thai lute
- Khaen (แคน) - Bamboo mouth organ
- Mor Lam (หมอลำ) - Traditional vocal style
"""

from typing import List, Dict, Tuple, Optional
import random
from tuneflow_py.models.note import Note
from .music_theory import (
    IsanMusicTheory, IsanScale, RhythmicPattern
)


class PhinGenerator:
    """
    Generates melodic patterns mimicking the Phin (Thai lute).
    
    The Phin is a plucked string instrument with a distinctive sound,
    often used for storytelling and emotional expression.
    """
    
    def __init__(self, root_note: int = 60, scale: IsanScale = IsanScale.PHIN_MODE):
        self.root_note = root_note
        self.scale = scale
        self.characteristics = IsanMusicTheory.PHIN_CHARACTERISTICS
        
    def generate_melody(self, duration_ticks: int, tempo: int,
                       mood: str = 'happy') -> List[Dict]:
        """
        Generate a Phin-style melody.
        
        Args:
            duration_ticks: Total duration in ticks
            tempo: BPM
            mood: Musical mood
            
        Returns:
            List of note dictionaries with MIDI note, start, duration, velocity
        """
        notes = []
        scale_notes = IsanMusicTheory.get_scale_across_octaves(
            self.scale, self.root_note, 2
        )
        
        # Tempo adjustment based on Phin characteristics
        effective_tempo = max(min(tempo, 120), 80)
        
        # Calculate note timing (in ticks, assuming 480 ticks per quarter note)
        ticks_per_quarter = 480
        current_tick = 0
        
        mood_params = IsanMusicTheory.analyze_mood_characteristics(mood)
        
        while current_tick < duration_ticks:
            # Phin typically plays flowing melodic lines
            note_duration = random.choice([
                ticks_per_quarter,  # Quarter note
                ticks_per_quarter * 2,  # Half note
                ticks_per_quarter // 2,  # Eighth note
                int(ticks_per_quarter * 1.5)  # Dotted quarter
            ])
            
            # Select note from scale with melodic contour
            if len(notes) == 0:
                # Start on tonic or dominant
                midi_note = random.choice([scale_notes[0], scale_notes[4]])
            else:
                # Stepwise motion with occasional leaps
                last_note = notes[-1]['pitch']
                last_idx = scale_notes.index(last_note) if last_note in scale_notes else 0
                
                # Melodic tendency: stepwise > leaps
                move = random.choices(
                    [-2, -1, 0, 1, 2, 3, -3],
                    weights=[5, 30, 5, 30, 5, 15, 10]
                )[0]
                
                new_idx = max(0, min(len(scale_notes) - 1, last_idx + move))
                midi_note = scale_notes[new_idx]
            
            # Velocity varies by mood and phrasing
            if mood_params['dynamics'] == 'forte':
                velocity = random.randint(85, 110)
            elif mood_params['dynamics'] == 'piano':
                velocity = random.randint(50, 75)
            else:
                velocity = random.randint(70, 95)
            
            # Add expression to certain notes (ornaments)
            if random.random() < 0.2:  # 20% chance of ornament
                ornament = random.choice(['bend', 'slide', 'hammer-on'])
                ornament_data = IsanMusicTheory.get_ornament_pattern(ornament)
                # Adjust velocity for ornament
                velocity = int(velocity * 0.9)
            
            notes.append({
                'pitch': midi_note,
                'start_tick': current_tick,
                'duration_ticks': note_duration,
                'velocity': velocity
            })
            
            # Add occasional grace notes
            if random.random() < 0.15:  # 15% chance
                grace_note = midi_note + random.choice([-1, 1, 2])
                grace_duration = ticks_per_quarter // 8
                notes.append({
                    'pitch': grace_note,
                    'start_tick': current_tick,
                    'duration_ticks': grace_duration,
                    'velocity': velocity - 15
                })
            
            current_tick += note_duration
            
        return notes


class KhaenGenerator:
    """
    Generates polyphonic patterns mimicking the Khaen (bamboo mouth organ).
    
    The Khaen is unique for its ability to play melody and drone simultaneously,
    creating a hypnotic, communal sound.
    """
    
    def __init__(self, root_note: int = 60, scale: IsanScale = IsanScale.KHAEN_MODE):
        self.root_note = root_note
        self.scale = scale
        self.characteristics = IsanMusicTheory.KHAEN_CHARACTERISTICS
        
    def generate_pattern(self, duration_ticks: int, tempo: int,
                        mood: str = 'festive') -> Dict[str, List[Dict]]:
        """
        Generate Khaen-style pattern with drone and melody.
        
        Args:
            duration_ticks: Total duration in ticks
            tempo: BPM
            mood: Musical mood
            
        Returns:
            Dictionary with 'drone' and 'melody' note lists
        """
        drone_notes = self._generate_drone(duration_ticks)
        melody_notes = self._generate_melody(duration_ticks, tempo, mood)
        
        return {
            'drone': drone_notes,
            'melody': melody_notes
        }
    
    def _generate_drone(self, duration_ticks: int) -> List[Dict]:
        """Generate continuous drone notes (tonic and fifth)"""
        notes = []
        ticks_per_quarter = 480
        
        # Khaen drone typically uses root and perfect fifth
        drone_pitches = [self.root_note, self.root_note + 7]
        
        current_tick = 0
        while current_tick < duration_ticks:
            # Long sustained notes for drone
            note_duration = ticks_per_quarter * 4  # Whole note
            
            for pitch in drone_pitches:
                notes.append({
                    'pitch': pitch,
                    'start_tick': current_tick,
                    'duration_ticks': min(note_duration, duration_ticks - current_tick),
                    'velocity': 65  # Moderate, constant velocity
                })
            
            current_tick += note_duration
            
        return notes
    
    def _generate_melody(self, duration_ticks: int, tempo: int,
                        mood: str) -> List[Dict]:
        """Generate rhythmic melody over the drone"""
        notes = []
        scale_notes = IsanMusicTheory.get_scale_across_octaves(
            self.scale, self.root_note + 12, 2  # Octave above drone
        )
        
        ticks_per_quarter = 480
        current_tick = 0
        
        mood_params = IsanMusicTheory.analyze_mood_characteristics(mood)
        
        while current_tick < duration_ticks:
            # Khaen melody is more rhythmic and repetitive
            note_duration = random.choice([
                ticks_per_quarter // 2,  # Eighth note
                ticks_per_quarter,  # Quarter note
                ticks_per_quarter // 4  # Sixteenth note (for fast passages)
            ])
            
            # Create rhythmic patterns
            if random.random() < 0.3:  # 30% chance of rest
                current_tick += note_duration
                continue
            
            # Select note with emphasis on scale degrees 1, 3, 5
            weights = [3, 1, 2, 1, 3, 1, 1][:len(scale_notes)]
            midi_note = random.choices(scale_notes, weights=weights)[0]
            
            velocity = random.randint(75, 100)
            
            notes.append({
                'pitch': midi_note,
                'start_tick': current_tick,
                'duration_ticks': note_duration,
                'velocity': velocity
            })
            
            current_tick += note_duration
            
        return notes


class MorLamGenerator:
    """
    Generates vocal-style patterns mimicking Mor Lam (traditional talk-singing).
    
    Mor Lam is characterized by rapid, rhythmic delivery with speech-like qualities,
    often telling stories or engaging in witty banter.
    """
    
    def __init__(self, root_note: int = 65, scale: IsanScale = IsanScale.PENTATONIC_MAJOR):
        self.root_note = root_note  # Typically in middle of vocal range
        self.scale = scale
        self.characteristics = IsanMusicTheory.MOR_LAM_CHARACTERISTICS
        
    def generate_vocal_line(self, duration_ticks: int, tempo: int,
                           mood: str = 'festive') -> List[Dict]:
        """
        Generate Mor Lam style vocal melody.
        
        Args:
            duration_ticks: Total duration in ticks
            tempo: BPM (typically fast, 120-160)
            mood: Musical mood
            
        Returns:
            List of note dictionaries
        """
        notes = []
        scale_notes = IsanMusicTheory.get_scale_across_octaves(
            self.scale, self.root_note - 12, 3
        )
        
        # Filter to vocal range
        vocal_range = self.characteristics['range']
        scale_notes = [n for n in scale_notes 
                      if vocal_range[0] <= n <= vocal_range[1]]
        
        ticks_per_quarter = 480
        current_tick = 0
        
        # Mor Lam is characterized by rapid syllabic delivery
        while current_tick < duration_ticks:
            # Short, percussive notes
            note_duration = random.choice([
                ticks_per_quarter // 4,  # Sixteenth note
                ticks_per_quarter // 2,  # Eighth note
                ticks_per_quarter // 8,  # Thirty-second note
                int(ticks_per_quarter * 0.75)  # Dotted eighth
            ])
            
            # Occasional phrase breaks
            if random.random() < 0.15:  # 15% chance of rest
                current_tick += ticks_per_quarter // 2
                continue
            
            # Stepwise motion with occasional leaps (speech-like)
            if len(notes) == 0:
                midi_note = scale_notes[len(scale_notes) // 2]  # Start mid-range
            else:
                last_note = notes[-1]['pitch']
                last_idx = scale_notes.index(last_note) if last_note in scale_notes else 0
                
                # Predominantly stepwise with occasional jumps
                move = random.choices(
                    [-1, 0, 1, 2, -2, 3, -3],
                    weights=[35, 5, 35, 10, 10, 3, 2]
                )[0]
                
                new_idx = max(0, min(len(scale_notes) - 1, last_idx + move))
                midi_note = scale_notes[new_idx]
            
            # Variable velocity for expressive delivery
            velocity = random.randint(80, 105)
            
            # Accents on strong beats
            if current_tick % ticks_per_quarter == 0:
                velocity += 10
            
            notes.append({
                'pitch': midi_note,
                'start_tick': current_tick,
                'duration_ticks': note_duration,
                'velocity': min(127, velocity)
            })
            
            current_tick += note_duration
            
        return notes
    
    def generate_call_and_response(self, duration_ticks: int, tempo: int) -> Dict[str, List[Dict]]:
        """
        Generate call-and-response pattern typical in Mor Lam.
        
        Returns:
            Dictionary with 'call' and 'response' vocal lines
        """
        half_duration = duration_ticks // 2
        
        call = self.generate_vocal_line(half_duration, tempo, 'festive')
        
        # Response uses different range but similar pattern
        response_gen = MorLamGenerator(
            root_note=self.root_note + 7,  # Fifth higher
            scale=self.scale
        )
        response = response_gen.generate_vocal_line(half_duration, tempo, 'festive')
        
        # Offset response to second half
        for note in response:
            note['start_tick'] += half_duration
        
        return {
            'call': call,
            'response': response
        }
