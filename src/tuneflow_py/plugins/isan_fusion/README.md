# 🎵 IsanFusion Composer Agent

**An advanced AI music creator that blends traditional Thai-Isan music with modern international genres**

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.7+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

---

## 🌟 Overview

IsanFusion Composer Agent is a TuneFlow plugin that analyzes and recreates the musical styles of **traditional Isan instruments** and seamlessly blends them into **modern international genres**.

### Traditional Isan Instruments

- **Phin (พิณ)** - Thai lute with melodic, storytelling character
- **Khaen (แคน)** - Bamboo mouth organ with hypnotic drone and melody
- **Mor Lam (หมอลำ)** - Traditional talk-singing vocal style

### Supported Modern Genres

- **Pop** - Catchy hooks with modern production
- **EDM** - Electronic dance music with synthesized traditional elements
- **Lo-Fi** - Chill, nostalgic atmosphere
- **Jazz** - Sophisticated improvisation with Isan modal scales

---

## 🎯 Features

### 🎼 Musical Intelligence

- **Scale Analysis**: Authentic Isan pentatonic, heptatonic, and modal scales
- **Rhythmic Patterns**: Traditional 6/8, 2/4, and syncopated rhythms
- **Ornamentation**: Bends, slides, hammer-ons, and vibrato
- **Mood Adaptation**: Happy, melancholic, festive, and dreamy characteristics

### 🎛️ Genre Fusion

- **Pop Fusion**: Isan melodic hooks with verse-chorus structure
- **EDM Fusion**: Rhythmic patterns as synthesized drop elements
- **Lo-Fi Fusion**: Laid-back melodies with nostalgic atmosphere
- **Jazz Fusion**: Modal improvisation with walking bass and complex harmonies

### 🎨 Sound Design

- Comprehensive synthesis recommendations
- Instrument-specific timbre guidance
- Genre-appropriate effects processing
- Traditional-to-modern sound translation

---

## 🚀 Usage

### In TuneFlow DAW

1. **Load the Plugin**: Select "IsanFusion Composer" from the plugin menu
2. **Choose Your Instrument**: Phin, Khaen, or Mor Lam
3. **Select Genre**: Pop, EDM, Lo-Fi, or Jazz
4. **Set Mood**: Happy, Melancholic, Festive, or Dreamy
5. **Configure Parameters**:
   - Tempo (BPM): 60-180
   - Key: Any major or minor key
   - Duration: 2-16 bars
6. **Generate**: Click to create your fusion music!

### Programmatic Usage

```python
from tuneflow_py.plugins.isan_fusion import IsanFusionPlugin
from tuneflow_py.models.song import Song

# Create a song
song = Song()

# Set parameters
params = {
    "instrument": "phin",
    "genre": "lofi",
    "mood": "dreamy",
    "bpm": 85,
    "key": "C",
    "duration_bars": 4,
    "track_index": 0,
    "insert_position": 0
}

# Generate fusion music
IsanFusionPlugin.run(song, params)
```

### Using Individual Components

```python
from tuneflow_py.plugins.isan_fusion import (
    PhinGenerator, KhaenGenerator, MorLamGenerator,
    GenreFusionEngine, IsanMusicTheory, IsanScale
)

# Generate a Phin melody
phin = PhinGenerator(root_note=60, scale=IsanScale.PHIN_MODE)
melody = phin.generate_melody(
    duration_ticks=7680,  # 4 bars
    tempo=85,
    mood='dreamy'
)

# Create a fusion
fusion = GenreFusionEngine(
    instrument='khaen',
    genre='edm',
    mood='festive',
    bpm=128,
    key='Am'
)
result = fusion.generate_fusion(duration_ticks=7680)

# Get sound design tips
sound_design = fusion.get_sound_design_recommendations()
print(sound_design)
```

---

## 🎼 Musical Theory Background

### Isan Scales

The plugin uses authentic Isan musical scales:

1. **Pentatonic Major**: C-D-E-G-A (0-2-4-7-9 semitones)
2. **Pentatonic Minor**: C-Eb-F-G-Bb (0-3-5-7-10)
3. **Phin Mode**: C-D-Eb-G-A (0-2-3-7-9)
4. **Khaen Mode**: C-D-E-G-A-B (0-2-4-7-9-11)
5. **Heptatonic**: C-D-E-F-G-A-B (standard major scale)

### Rhythmic Patterns

- **6/8 Time**: Flowing, dance-like (common in Mor Lam)
- **2/4 Time**: March-like, energetic (traditional dance)
- **4/4 Time**: Modern, steady (for fusion)
- **Syncopated**: Off-beat emphasis (festive style)

### Instrument Characteristics

#### Phin (พิณ)

- **Range**: E2 to E5 (MIDI 40-76)
- **Technique**: Plucking with ornamentation
- **Tempo**: 80-120 BPM
- **Expression**: Melodic, storytelling, emotional

#### Khaen (แคน)

- **Range**: C3 to C6 (MIDI 48-84)
- **Technique**: Continuous breath, polyphonic
- **Tempo**: 90-140 BPM
- **Expression**: Hypnotic, rhythmic, communal

#### Mor Lam (หมอลำ)

- **Range**: G3 to G5 (MIDI 55-79)
- **Technique**: Syllabic, percussive delivery
- **Tempo**: 120-160 BPM
- **Expression**: Narrative, witty, improvisational

---

## 🎛️ Sound Design Guide

### Synthesizing Isan Timbres

#### Phin Synthesis

```
Type: Plucked String / Karplus-Strong
Waveform: Sawtooth with filtered harmonics
Envelope:
  - Attack: 5-10ms (fast)
  - Decay: 200-400ms (medium)
  - Sustain: 20-30% (low)
  - Release: 300-500ms (medium)
Effects:
  - Light room reverb
  - Subtle chorus for richness
  - EQ boost at 2-4kHz for presence
Character: Warm, resonant, slightly metallic
```

#### Khaen Synthesis

```
Type: Reed Organ / FM Synthesis
Waveform: Square wave with odd harmonics
Envelope:
  - Attack: 50-100ms (slow)
  - Sustain: 100% (full, sustained)
  - Release: 200-300ms (medium)
Effects:
  - Ensemble/chorus for thickness
  - Cathedral reverb
  - Slight detuning for richness
Character: Nasal, reedy, hypnotic drone
```

#### Mor Lam Synthesis

```
Type: Vocal Synthesis / Formant Filter
Processing: Formant shifting, throat modeling
Envelope:
  - Attack: 1-5ms (very fast)
  - Articulation: Staccato to legato
Effects:
  - Plate reverb
  - Vocal doubling
  - De-esser
  - Compression (4:1 ratio)
Character: Speech-like, percussive, dynamic
```

### Genre-Specific Processing

#### Pop Production

- Sidechain compression for punch
- Saturation for warmth
- Stereo widening for modern sound
- Clean, polished production

#### EDM Production

- Heavy compression for energy
- Distortion/bit crushing for edge
- Filter automation for movement
- Large reverb on drops

#### Lo-Fi Production

- Vinyl simulation for nostalgia
- Tape saturation for warmth
- Low-pass filter (reduce brightness)
- Background noise/crackle

#### Jazz Production

- Natural room reverb for space
- Minimal compression for dynamics
- Tube warmth/saturation
- Subtle EQ for acoustic feel

---

## 🧠 Technical Architecture

### Module Structure

```
isan_fusion/
├── __init__.py              # Package initialization
├── isan_fusion_plugin.py    # Main TuneFlow plugin
├── music_theory.py          # Isan musical theory
├── instruments.py           # Instrument generators
├── fusion_engine.py         # Genre fusion logic
└── README.md               # This file
```

### Core Classes

1. **IsanMusicTheory**: Scales, rhythms, and theoretical foundations
2. **PhinGenerator**: Generates Phin-style melodies
3. **KhaenGenerator**: Creates polyphonic Khaen patterns
4. **MorLamGenerator**: Produces vocal-style lines
5. **GenreFusionEngine**: Blends Isan elements with modern genres
6. **IsanFusionPlugin**: TuneFlow integration layer

---

## 📊 Parameter Reference

| Parameter | Type | Range/Options | Default | Description |
|-----------|------|---------------|---------|-------------|
| `instrument` | Select | phin, khaen, mor_lam | phin | Traditional Isan instrument |
| `genre` | Select | pop, edm, lofi, jazz | lofi | Modern music genre |
| `mood` | Select | happy, melancholic, festive, dreamy | dreamy | Musical mood/emotion |
| `bpm` | Slider | 60-180 | 85 | Tempo in beats per minute |
| `key` | Select | C, Cm, D, Dm, ... | C | Musical key |
| `duration_bars` | Slider | 2-16 | 4 | Length in bars |
| `track_index` | Track | 0-N | 0 | Target track index |
| `insert_position` | Slider | 0-128 | 0 | Insert position (beats) |

---

## 🎨 Example Fusion Concepts

### 1. Phin + Lo-Fi = "Bangkok Nights"

**Concept**: Dreamy Phin melodies over lo-fi beats with tape saturation

```python
params = {
    "instrument": "phin",
    "genre": "lofi",
    "mood": "dreamy",
    "bpm": 85,
    "key": "Am"
}
```

**Sound**: Nostalgic, Eastern-influenced chill hop with warm analog character

### 2. Khaen + EDM = "Temple Rave"

**Concept**: Hypnotic Khaen patterns as synthesized drop elements

```python
params = {
    "instrument": "khaen",
    "genre": "edm",
    "mood": "festive",
    "bpm": 128,
    "key": "Em"
}
```

**Sound**: High-energy dance music with traditional Thai flavor

### 3. Mor Lam + Jazz = "Mekong Blue"

**Concept**: Talk-singing vocal style as jazz improvisation

```python
params = {
    "instrument": "mor_lam",
    "genre": "jazz",
    "mood": "melancholic",
    "bpm": 110,
    "key": "Bbm"
}
```

**Sound**: Sophisticated blend of Thai narrative tradition and jazz expression

### 4. Phin + Pop = "Modern Isan"

**Concept**: Catchy Phin hooks in radio-friendly pop structure

```python
params = {
    "instrument": "phin",
    "genre": "pop",
    "mood": "happy",
    "bpm": 120,
    "key": "G"
}
```

**Sound**: Accessible, upbeat fusion with global appeal

---

## 🔧 Development

### Requirements

- Python 3.7+
- tuneflow-py SDK
- No external audio libraries required (symbolic generation)

### Installation for Development

```bash
# Clone the repository
git clone https://github.com/your-repo/tuneflow-py.git
cd tuneflow-py

# Install in development mode
pip install -e .

# Run tests
pytest test/
```

### Testing the Plugin

```python
# test_isan_fusion.py
from tuneflow_py.plugins.isan_fusion import IsanFusionPlugin
from tuneflow_py.models.song import Song

def test_phin_lofi_fusion():
    song = Song()
    params = {
        "instrument": "phin",
        "genre": "lofi",
        "mood": "dreamy",
        "bpm": 85,
        "key": "C",
        "duration_bars": 4,
        "track_index": 0,
        "insert_position": 0
    }
    
    IsanFusionPlugin.run(song, params)
    
    # Verify track was created
    assert len(song.get_tracks()) > 0
    
    # Verify notes were generated
    track = song.get_tracks()[0]
    clips = track.get_midi_clips()
    assert len(clips) > 0

if __name__ == "__main__":
    test_phin_lofi_fusion()
    print("✅ Test passed!")
```

---

## 🌐 Cultural Context

### About Isan Music

**Isan** (อีสาน) is the northeastern region of Thailand, known for its distinctive culture and music. Isan music is characterized by:

- **Pentatonic scales** derived from ancient traditions
- **Storytelling focus** through instruments and vocals
- **Community participation** in musical events
- **Improvisation** and wit in Mor Lam performances

### The Instruments

#### Phin (พิณ)

A plucked string instrument with 3 strings, often called the "Thai guitar." Used for accompanying singers and telling stories. Its sweet, resonant tone expresses deep emotions.

#### Khaen (แคน)

A bamboo mouth organ with multiple pipes, capable of playing melody and drone simultaneously. Symbol of Isan culture, used in festivals and ceremonies. Creates a hypnotic, communal sound.

#### Mor Lam (หมอลำ)

Not an instrument but a vocal performance style. Mor Lam singers are storytellers who combine singing, speaking, and rhythmic delivery. Often includes witty improvisation and social commentary.

### Fusion Philosophy

This plugin aims to:

1. **Preserve authentic characteristics** of traditional Isan music
2. **Make it accessible** to modern producers and audiences
3. **Create new musical possibilities** through cultural fusion
4. **Respect and celebrate** Thai musical heritage

---

## 📚 References

### Musical Theory

- Thai Music Scales and Modes
- Southeast Asian Pentatonic Systems
- Isan Folk Music Traditions
- Contemporary Thai Pop Fusion

### Technical Resources

- TuneFlow Plugin Development Guide
- MIDI Note Generation Algorithms
- Digital Synthesis Techniques
- Genre-Specific Production Techniques

---

## 🤝 Contributing

We welcome contributions! Areas for expansion:

- Additional Isan instruments (Saw, Pin, So)
- More genre fusions (R&B, Rock, Classical)
- Regional variations (Lanna, Southern Thai)
- Audio synthesis (beyond MIDI)
- Machine learning for style transfer

---

## 📜 License

MIT License - See LICENSE file for details

---

## 🙏 Acknowledgments

- Traditional Isan musicians and cultural preservationists
- TuneFlow team for the excellent plugin framework
- Thai music scholars and ethnomusicologists
- GenSpark AI for development support

---

## 📧 Contact

**Author**: GenSpark AI  
**Version**: 1.0.0  
**Last Updated**: 2025-11-01

For questions, suggestions, or collaboration:
- GitHub Issues: [tuneflow-py/issues](https://github.com/your-repo/tuneflow-py/issues)
- Documentation: [TuneFlow Developer Docs](https://help.tuneflow.com/en/developer)

---

## 🎵 Generate Your Fusion Music Today!

Blend the soul of traditional Thai-Isan music with the energy of modern genres. Create something unique, authentic, and globally appealing.

**สวัสดี (Sawasdee)** and happy music making! 🎶
