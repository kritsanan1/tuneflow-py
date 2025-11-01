"""
Genre Fusion Engine

Blends traditional Isan musical elements with modern international genres:
- Pop
- EDM (Electronic Dance Music)
- Lo-Fi
- Jazz
"""

from typing import List, Dict, Optional, Tuple
import random
from .music_theory import IsanMusicTheory, IsanScale, RhythmicPattern
from .instruments import PhinGenerator, KhaenGenerator, MorLamGenerator


class GenreFusionEngine:
    """
    Core fusion engine that blends Isan traditional music with modern genres.
    
    Maintains the soul and character of Isan music while adapting it to
    contemporary production styles and harmonic frameworks.
    """
    
    SUPPORTED_GENRES = ['pop', 'edm', 'lofi', 'jazz']
    
    def __init__(self, instrument: str, genre: str, mood: str,
                 bpm: int, key: str = "C"):
        """
        Initialize the fusion engine.
        
        Args:
            instrument: 'phin', 'khaen', or 'mor_lam'
            genre: 'pop', 'edm', 'lofi', or 'jazz'
            mood: 'happy', 'melancholic', 'festive', or 'dreamy'
            bpm: Tempo in beats per minute
            key: Musical key (e.g., 'C', 'Am', 'D', 'Bb')
        """
        self.instrument = instrument.lower()
        self.genre = genre.lower()
        self.mood = mood.lower()
        self.bpm = bpm
        self.key = key
        
        # Parse key to get root note and mode
        self.root_note, self.mode = self._parse_key(key)
        
        # Select appropriate Isan scale based on mode
        self.isan_scale = self._select_isan_scale()
        
        # Initialize instrument generator
        self.instrument_generator = self._create_instrument_generator()
        
    def _parse_key(self, key: str) -> Tuple[int, str]:
        """Parse key string to MIDI root note and mode (major/minor)"""
        # Note name to MIDI mapping (C4 = 60)
        note_map = {
            'C': 60, 'C#': 61, 'Db': 61,
            'D': 62, 'D#': 63, 'Eb': 63,
            'E': 64,
            'F': 65, 'F#': 66, 'Gb': 66,
            'G': 67, 'G#': 68, 'Ab': 68,
            'A': 69, 'A#': 70, 'Bb': 70,
            'B': 71
        }
        
        # Determine if minor
        is_minor = 'm' in key.lower() or 'minor' in key.lower()
        
        # Extract note name (remove 'minor', 'm', etc.)
        note_name = key.replace('minor', '').replace('m', '').strip()
        
        root = note_map.get(note_name, 60)  # Default to C
        mode = 'minor' if is_minor else 'major'
        
        return root, mode
    
    def _select_isan_scale(self) -> IsanScale:
        """Select appropriate Isan scale based on key mode and instrument"""
        if self.mode == 'minor':
            if self.instrument == 'phin':
                return IsanScale.PHIN_MODE
            else:
                return IsanScale.PENTATONIC_MINOR
        else:
            if self.instrument == 'khaen':
                return IsanScale.KHAEN_MODE
            else:
                return IsanScale.PENTATONIC_MAJOR
    
    def _create_instrument_generator(self):
        """Create the appropriate instrument generator"""
        if self.instrument == 'phin':
            return PhinGenerator(self.root_note, self.isan_scale)
        elif self.instrument == 'khaen':
            return KhaenGenerator(self.root_note, self.isan_scale)
        elif self.instrument == 'mor_lam' or self.instrument == 'morlam':
            return MorLamGenerator(self.root_note + 5, self.isan_scale)  # Vocal range
        else:
            # Default to Phin
            return PhinGenerator(self.root_note, self.isan_scale)
    
    def generate_fusion(self, duration_ticks: int = 7680) -> Dict:
        """
        Generate fused musical pattern.
        
        Args:
            duration_ticks: Duration in MIDI ticks (default: 7680 = 4 bars at 480 TPQ)
            
        Returns:
            Dictionary with generated notes and metadata
        """
        if self.genre == 'pop':
            return self._generate_pop_fusion(duration_ticks)
        elif self.genre == 'edm':
            return self._generate_edm_fusion(duration_ticks)
        elif self.genre == 'lofi':
            return self._generate_lofi_fusion(duration_ticks)
        elif self.genre == 'jazz':
            return self._generate_jazz_fusion(duration_ticks)
        else:
            return self._generate_pop_fusion(duration_ticks)  # Default
    
    def _generate_pop_fusion(self, duration_ticks: int) -> Dict:
        """
        Fuse Isan elements with Pop characteristics.
        
        Pop approach:
        - Catchy melodic hooks from Isan instruments
        - 4/4 time signature
        - Clear verse-chorus structure
        - Modern chord progressions
        """
        # Generate base Isan melody
        if self.instrument == 'khaen':
            pattern = self.instrument_generator.generate_pattern(
                duration_ticks, self.bpm, self.mood
            )
            melody_notes = pattern['melody']
            accompaniment = pattern['drone']
        else:
            if self.instrument == 'mor_lam':
                melody_notes = self.instrument_generator.generate_vocal_line(
                    duration_ticks, self.bpm, self.mood
                )
            else:
                melody_notes = self.instrument_generator.generate_melody(
                    duration_ticks, self.bpm, self.mood
                )
            accompaniment = []
        
        # Add pop-style rhythmic backing
        backing = self._generate_pop_backing(duration_ticks)
        
        # Add bass line
        bass = self._generate_pop_bass(duration_ticks)
        
        return {
            'melody': melody_notes,
            'accompaniment': accompaniment,
            'backing': backing,
            'bass': bass,
            'metadata': {
                'genre': 'pop',
                'instrument': self.instrument,
                'fusion_concept': f'{self.instrument.capitalize()} melodic hooks with modern pop structure',
                'bpm': self.bpm,
                'key': self.key,
                'mood': self.mood
            }
        }
    
    def _generate_edm_fusion(self, duration_ticks: int) -> Dict:
        """
        Fuse Isan elements with EDM characteristics.
        
        EDM approach:
        - Rhythmic Isan patterns as drop elements
        - Build-up and breakdown structure
        - Synthesized versions of traditional timbres
        - Heavy beat emphasis
        """
        # Generate rhythmic Isan pattern
        if self.instrument == 'khaen':
            pattern = self.instrument_generator.generate_pattern(
                duration_ticks, self.bpm, self.mood
            )
            lead = pattern['melody']
            pad = pattern['drone']
        else:
            if self.instrument == 'mor_lam':
                lead = self.instrument_generator.generate_vocal_line(
                    duration_ticks, self.bpm, 'festive'
                )
            else:
                lead = self.instrument_generator.generate_melody(
                    duration_ticks, self.bpm, 'festive'
                )
            pad = []
        
        # Add EDM-style elements
        kick = self._generate_edm_kick(duration_ticks)
        synth_stabs = self._generate_synth_stabs(duration_ticks)
        
        return {
            'lead': lead,
            'pad': pad,
            'kick': kick,
            'synth_stabs': synth_stabs,
            'metadata': {
                'genre': 'edm',
                'instrument': self.instrument,
                'fusion_concept': f'{self.instrument.capitalize()} patterns as synthesized EDM lead',
                'bpm': self.bpm,
                'key': self.key,
                'mood': self.mood,
                'sound_design': 'Use pluck/lead synths to emulate traditional timbre'
            }
        }
    
    def _generate_lofi_fusion(self, duration_ticks: int) -> Dict:
        """
        Fuse Isan elements with Lo-Fi characteristics.
        
        Lo-Fi approach:
        - Laid-back Isan melodies
        - Slower tempos
        - Atmospheric and nostalgic
        - Minimal arrangement
        """
        # Adjust tempo for lo-fi feel (if too fast)
        effective_bpm = min(self.bpm, 90)
        
        # Generate mellow Isan melody
        if self.instrument == 'phin':
            melody = self.instrument_generator.generate_melody(
                duration_ticks, effective_bpm, 'dreamy'
            )
        elif self.instrument == 'khaen':
            pattern = self.instrument_generator.generate_pattern(
                duration_ticks, effective_bpm, 'dreamy'
            )
            melody = pattern['melody']
            drone = pattern['drone']
        else:
            melody = self.instrument_generator.generate_vocal_line(
                duration_ticks, effective_bpm, 'dreamy'
            )
            drone = []
        
        # Add lo-fi elements
        chords = self._generate_lofi_chords(duration_ticks)
        
        return {
            'melody': melody,
            'chords': chords,
            'metadata': {
                'genre': 'lofi',
                'instrument': self.instrument,
                'fusion_concept': f'{self.instrument.capitalize()} provides nostalgic, Eastern melody over lo-fi beats',
                'bpm': effective_bpm,
                'key': self.key,
                'mood': 'dreamy',
                'sound_design': 'Add vinyl crackle, tape saturation, subtle reverb'
            }
        }
    
    def _generate_jazz_fusion(self, duration_ticks: int) -> Dict:
        """
        Fuse Isan elements with Jazz characteristics.
        
        Jazz approach:
        - Isan modal scales as jazz modes
        - Improvisational feel
        - Swing rhythm
        - Complex harmonies
        """
        # Generate expressive Isan melody
        if self.instrument == 'phin':
            melody = self.instrument_generator.generate_melody(
                duration_ticks, self.bpm, self.mood
            )
        elif self.instrument == 'khaen':
            pattern = self.instrument_generator.generate_pattern(
                duration_ticks, self.bpm, self.mood
            )
            melody = pattern['melody']
        else:
            call_response = self.instrument_generator.generate_call_and_response(
                duration_ticks, self.bpm
            )
            melody = call_response['call'] + call_response['response']
        
        # Add jazz elements
        walking_bass = self._generate_walking_bass(duration_ticks)
        jazz_chords = self._generate_jazz_chords(duration_ticks)
        
        return {
            'melody': melody,
            'bass': walking_bass,
            'chords': jazz_chords,
            'metadata': {
                'genre': 'jazz',
                'instrument': self.instrument,
                'fusion_concept': f'{self.instrument.capitalize()} modal patterns as jazz improvisation',
                'bpm': self.bpm,
                'key': self.key,
                'mood': self.mood,
                'sound_design': 'Use warm, acoustic timbres with natural reverb'
            }
        }
    
    # Helper methods for generating genre-specific elements
    
    def _generate_pop_backing(self, duration_ticks: int) -> List[Dict]:
        """Generate pop-style rhythmic backing"""
        notes = []
        ticks_per_quarter = 480
        
        # Simple 4-on-the-floor pattern
        for tick in range(0, duration_ticks, ticks_per_quarter):
            notes.append({
                'pitch': 36,  # Kick drum (C1)
                'start_tick': tick,
                'duration_ticks': ticks_per_quarter // 4,
                'velocity': 100
            })
            
            # Snare on 2 and 4
            if (tick // ticks_per_quarter) % 4 in [1, 3]:
                notes.append({
                    'pitch': 38,  # Snare (D1)
                    'start_tick': tick,
                    'duration_ticks': ticks_per_quarter // 4,
                    'velocity': 95
                })
        
        return notes
    
    def _generate_pop_bass(self, duration_ticks: int) -> List[Dict]:
        """Generate pop bass line following root notes"""
        notes = []
        ticks_per_quarter = 480
        
        scale_notes = IsanMusicTheory.get_scale_notes(self.isan_scale, self.root_note - 24)
        
        for tick in range(0, duration_ticks, ticks_per_quarter * 2):
            bass_note = random.choice(scale_notes[:3])  # Root, 2nd, 3rd
            notes.append({
                'pitch': bass_note,
                'start_tick': tick,
                'duration_ticks': ticks_per_quarter * 2,
                'velocity': 85
            })
        
        return notes
    
    def _generate_edm_kick(self, duration_ticks: int) -> List[Dict]:
        """Generate EDM four-on-the-floor kick pattern"""
        notes = []
        ticks_per_quarter = 480
        
        for tick in range(0, duration_ticks, ticks_per_quarter):
            notes.append({
                'pitch': 36,  # Kick
                'start_tick': tick,
                'duration_ticks': ticks_per_quarter // 8,
                'velocity': 110
            })
        
        return notes
    
    def _generate_synth_stabs(self, duration_ticks: int) -> List[Dict]:
        """Generate synth stab accents"""
        notes = []
        ticks_per_quarter = 480
        
        scale_notes = IsanMusicTheory.get_scale_notes(self.isan_scale, self.root_note + 12)
        
        # Stabs on strong beats
        for tick in range(0, duration_ticks, ticks_per_quarter * 2):
            chord_notes = [scale_notes[0], scale_notes[2], scale_notes[4]]
            for note in chord_notes:
                notes.append({
                    'pitch': note,
                    'start_tick': tick,
                    'duration_ticks': ticks_per_quarter // 4,
                    'velocity': 100
                })
        
        return notes
    
    def _generate_lofi_chords(self, duration_ticks: int) -> List[Dict]:
        """Generate lo-fi chord progression"""
        notes = []
        ticks_per_quarter = 480
        
        scale_notes = IsanMusicTheory.get_scale_notes(self.isan_scale, self.root_note)
        
        # Simple chord progression (I - V - vi - IV style)
        chord_roots = [scale_notes[0], scale_notes[4], scale_notes[5], scale_notes[3]]
        
        chord_duration = ticks_per_quarter * 4  # One chord per bar
        
        for i, tick in enumerate(range(0, duration_ticks, chord_duration)):
            root = chord_roots[i % len(chord_roots)]
            # Create triad
            third = IsanMusicTheory.quantize_to_scale(root + 4, self.isan_scale, self.root_note)
            fifth = IsanMusicTheory.quantize_to_scale(root + 7, self.isan_scale, self.root_note)
            
            for note in [root, third, fifth]:
                notes.append({
                    'pitch': note,
                    'start_tick': tick,
                    'duration_ticks': chord_duration,
                    'velocity': 60  # Soft for lo-fi
                })
        
        return notes
    
    def _generate_walking_bass(self, duration_ticks: int) -> List[Dict]:
        """Generate jazz walking bass line"""
        notes = []
        ticks_per_quarter = 480
        
        scale_notes = IsanMusicTheory.get_scale_notes(self.isan_scale, self.root_note - 24)
        
        for tick in range(0, duration_ticks, ticks_per_quarter):
            # Walking bass moves stepwise through scale
            idx = (tick // ticks_per_quarter) % len(scale_notes)
            notes.append({
                'pitch': scale_notes[idx],
                'start_tick': tick,
                'duration_ticks': ticks_per_quarter,
                'velocity': 75
            })
        
        return notes
    
    def _generate_jazz_chords(self, duration_ticks: int) -> List[Dict]:
        """Generate jazz chord voicings"""
        notes = []
        ticks_per_quarter = 480
        
        scale_notes = IsanMusicTheory.get_scale_notes(self.isan_scale, self.root_note)
        
        # Jazz comping pattern (syncopated)
        for bar in range(duration_ticks // (ticks_per_quarter * 4)):
            base_tick = bar * ticks_per_quarter * 4
            
            # Syncopated chord hits
            for offset in [0, ticks_per_quarter * 2.5]:
                tick = base_tick + int(offset)
                
                # 7th chord voicing
                root = scale_notes[0]
                third = scale_notes[2]
                fifth = scale_notes[4]
                seventh = IsanMusicTheory.quantize_to_scale(
                    root + 11, self.isan_scale, self.root_note
                )
                
                for note in [root, third, fifth, seventh]:
                    notes.append({
                        'pitch': note + 12,  # Octave up for voicing
                        'start_tick': tick,
                        'duration_ticks': ticks_per_quarter,
                        'velocity': 70
                    })
        
        return notes
    
    def get_sound_design_recommendations(self) -> Dict[str, any]:
        """
        Get sound design recommendations for replicating Isan timbres.
        
        Returns:
            Dictionary with synthesis and processing recommendations
        """
        recommendations = {
            'phin': {
                'synth_type': 'Plucked string / Karplus-Strong',
                'waveform': 'Sawtooth with filtered harmonics',
                'attack': 'Fast (5-10ms)',
                'decay': 'Medium (200-400ms)',
                'sustain': 'Low (20-30%)',
                'release': 'Medium (300-500ms)',
                'effects': [
                    'Light reverb (room)',
                    'Subtle chorus for richness',
                    'EQ: boost 2-4kHz for presence'
                ],
                'character': 'Warm, resonant, slightly metallic'
            },
            'khaen': {
                'synth_type': 'Reed organ / FM synthesis',
                'waveform': 'Square wave with odd harmonics',
                'attack': 'Slow (50-100ms)',
                'decay': 'None (sustained)',
                'sustain': 'Full (100%)',
                'release': 'Medium (200-300ms)',
                'effects': [
                    'Ensemble/chorus for thickness',
                    'Cathedral reverb',
                    'Slight detuning for richness'
                ],
                'character': 'Nasal, reedy, hypnotic drone'
            },
            'mor_lam': {
                'synth_type': 'Vocal synthesis / formant filter',
                'processing': 'Formant shifting, throat modeling',
                'attack': 'Very fast (1-5ms)',
                'articulation': 'Staccato to legato',
                'effects': [
                    'Plate reverb',
                    'Vocal doubling',
                    'De-esser',
                    'Compression (4:1 ratio)'
                ],
                'character': 'Speech-like, percussive, dynamic'
            }
        }
        
        # Add genre-specific processing
        genre_processing = {
            'pop': [
                'Sidechain compression',
                'Saturation for warmth',
                'Stereo widening'
            ],
            'edm': [
                'Heavy compression',
                'Distortion/bit crushing',
                'Filter automation',
                'Large reverb for drops'
            ],
            'lofi': [
                'Vinyl simulation',
                'Tape saturation',
                'Low-pass filter (reduce brightness)',
                'Background noise/crackle'
            ],
            'jazz': [
                'Natural room reverb',
                'Minimal compression',
                'Tube warmth/saturation',
                'Subtle EQ for acoustic feel'
            ]
        }
        
        result = recommendations.get(self.instrument, recommendations['phin'])
        result['genre_processing'] = genre_processing.get(self.genre, [])
        
        return result
