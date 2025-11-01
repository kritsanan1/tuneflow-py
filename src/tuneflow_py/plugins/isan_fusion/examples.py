"""
IsanFusion Example Usage

Demonstrates various ways to use the IsanFusion Composer Agent.
"""

from tuneflow_py.models.song import Song
from tuneflow_py.plugins.isan_fusion import (
    IsanFusionPlugin,
    PhinGenerator,
    KhaenGenerator,
    MorLamGenerator,
    GenreFusionEngine,
    IsanMusicTheory,
    IsanScale
)


def example_1_phin_lofi():
    """Example 1: Phin + Lo-Fi = Bangkok Nights"""
    print("🎵 Example 1: Phin + Lo-Fi (Bangkok Nights)")
    print("=" * 60)
    
    song = Song()
    params = {
        "instrument": "phin",
        "genre": "lofi",
        "mood": "dreamy",
        "bpm": 85,
        "key": "Am",
        "duration_bars": 4,
        "track_index": 0,
        "insert_position": 0
    }
    
    IsanFusionPlugin.run(song, params)
    print("✅ Generated dreamy Phin melody over lo-fi beats\n")


def example_2_khaen_edm():
    """Example 2: Khaen + EDM = Temple Rave"""
    print("🎵 Example 2: Khaen + EDM (Temple Rave)")
    print("=" * 60)
    
    song = Song()
    params = {
        "instrument": "khaen",
        "genre": "edm",
        "mood": "festive",
        "bpm": 128,
        "key": "Em",
        "duration_bars": 8,
        "track_index": 0,
        "insert_position": 0
    }
    
    IsanFusionPlugin.run(song, params)
    print("✅ Generated high-energy Khaen patterns for EDM drop\n")


def example_3_morlam_jazz():
    """Example 3: Mor Lam + Jazz = Mekong Blue"""
    print("🎵 Example 3: Mor Lam + Jazz (Mekong Blue)")
    print("=" * 60)
    
    song = Song()
    params = {
        "instrument": "mor_lam",
        "genre": "jazz",
        "mood": "melancholic",
        "bpm": 110,
        "key": "Bbm",
        "duration_bars": 4,
        "track_index": 0,
        "insert_position": 0
    }
    
    IsanFusionPlugin.run(song, params)
    print("✅ Generated sophisticated Mor Lam jazz improvisation\n")


def example_4_phin_pop():
    """Example 4: Phin + Pop = Modern Isan"""
    print("🎵 Example 4: Phin + Pop (Modern Isan)")
    print("=" * 60)
    
    song = Song()
    params = {
        "instrument": "phin",
        "genre": "pop",
        "mood": "happy",
        "bpm": 120,
        "key": "G",
        "duration_bars": 4,
        "track_index": 0,
        "insert_position": 0
    }
    
    IsanFusionPlugin.run(song, params)
    print("✅ Generated catchy Phin hooks in pop structure\n")


def example_5_direct_generator_usage():
    """Example 5: Using instrument generators directly"""
    print("🎵 Example 5: Direct Generator Usage")
    print("=" * 60)
    
    # Generate a Phin melody
    print("📍 Generating Phin melody...")
    phin = PhinGenerator(root_note=60, scale=IsanScale.PHIN_MODE)
    phin_notes = phin.generate_melody(
        duration_ticks=7680,  # 4 bars at 480 TPQ
        tempo=85,
        mood='dreamy'
    )
    print(f"   Generated {len(phin_notes)} notes")
    
    # Generate a Khaen pattern
    print("📍 Generating Khaen pattern...")
    khaen = KhaenGenerator(root_note=60, scale=IsanScale.KHAEN_MODE)
    khaen_pattern = khaen.generate_pattern(
        duration_ticks=7680,
        tempo=128,
        mood='festive'
    )
    print(f"   Drone: {len(khaen_pattern['drone'])} notes")
    print(f"   Melody: {len(khaen_pattern['melody'])} notes")
    
    # Generate Mor Lam vocals
    print("📍 Generating Mor Lam vocal line...")
    morlam = MorLamGenerator(root_note=65, scale=IsanScale.PENTATONIC_MAJOR)
    vocal_notes = morlam.generate_vocal_line(
        duration_ticks=7680,
        tempo=140,
        mood='festive'
    )
    print(f"   Generated {len(vocal_notes)} notes")
    print("✅ Direct generation complete\n")


def example_6_fusion_engine():
    """Example 6: Using the fusion engine directly"""
    print("🎵 Example 6: Fusion Engine Direct Usage")
    print("=" * 60)
    
    # Create fusion engine
    fusion = GenreFusionEngine(
        instrument='khaen',
        genre='edm',
        mood='festive',
        bpm=128,
        key='Am'
    )
    
    # Generate fusion
    print("📍 Generating fusion...")
    result = fusion.generate_fusion(duration_ticks=7680)
    
    print(f"   Generated components:")
    for key, value in result.items():
        if isinstance(value, list):
            print(f"      {key}: {len(value)} notes")
        elif key == 'metadata':
            print(f"      metadata: {value.get('fusion_concept', 'N/A')}")
    
    # Get sound design recommendations
    print("\n🎛️ Sound Design Recommendations:")
    sound_design = fusion.get_sound_design_recommendations()
    print(f"   Synth Type: {sound_design.get('synth_type', 'N/A')}")
    if 'effects' in sound_design:
        for effect in sound_design['effects']:
            print(f"      - {effect}")
    
    print("✅ Fusion engine demo complete\n")


def example_7_music_theory():
    """Example 7: Using music theory utilities"""
    print("🎵 Example 7: Music Theory Utilities")
    print("=" * 60)
    
    # Get scale notes
    print("📍 Isan Scales:")
    for scale in IsanScale:
        notes = IsanMusicTheory.get_scale_notes(scale, root_note=60)
        print(f"   {scale.name}: {notes}")
    
    # Analyze mood characteristics
    print("\n📍 Mood Characteristics:")
    for mood in ['happy', 'melancholic', 'festive', 'dreamy']:
        params = IsanMusicTheory.analyze_mood_characteristics(mood)
        print(f"   {mood.capitalize()}:")
        print(f"      Tempo: {params['tempo_range']}")
        print(f"      Scale: {params['scale'].name}")
        print(f"      Rhythm: {params['rhythm'].value}")
    
    # Get instrument characteristics
    print("\n📍 Instrument Characteristics:")
    print(f"   Phin: {IsanMusicTheory.PHIN_CHARACTERISTICS['expression']}")
    print(f"   Khaen: {IsanMusicTheory.KHAEN_CHARACTERISTICS['expression']}")
    print(f"   Mor Lam: {IsanMusicTheory.MOR_LAM_CHARACTERISTICS['expression']}")
    
    print("✅ Music theory demo complete\n")


def example_8_multi_track_arrangement():
    """Example 8: Creating a multi-track arrangement"""
    print("🎵 Example 8: Multi-Track Arrangement")
    print("=" * 60)
    
    song = Song()
    
    # Track 1: Khaen drone and melody (EDM)
    print("📍 Adding Khaen EDM lead (Track 0)...")
    IsanFusionPlugin.run(song, {
        "instrument": "khaen",
        "genre": "edm",
        "mood": "festive",
        "bpm": 128,
        "key": "Em",
        "duration_bars": 8,
        "track_index": 0,
        "insert_position": 0
    })
    
    # Track 2: Phin melody (Lo-Fi style)
    print("📍 Adding Phin lo-fi melody (Track 1)...")
    IsanFusionPlugin.run(song, {
        "instrument": "phin",
        "genre": "lofi",
        "mood": "dreamy",
        "bpm": 128,
        "key": "Em",
        "duration_bars": 8,
        "track_index": 1,
        "insert_position": 0
    })
    
    # Track 3: Mor Lam vocals
    print("📍 Adding Mor Lam vocals (Track 2)...")
    IsanFusionPlugin.run(song, {
        "instrument": "mor_lam",
        "genre": "pop",
        "mood": "happy",
        "bpm": 128,
        "key": "Em",
        "duration_bars": 8,
        "track_index": 2,
        "insert_position": 0
    })
    
    print(f"✅ Multi-track arrangement complete!")
    print(f"   Total tracks: {len(song.get_tracks())}")
    print()


def run_all_examples():
    """Run all examples"""
    print("\n" + "=" * 60)
    print("  🎼 IsanFusion Composer Agent - Example Usage")
    print("=" * 60 + "\n")
    
    example_1_phin_lofi()
    example_2_khaen_edm()
    example_3_morlam_jazz()
    example_4_phin_pop()
    example_5_direct_generator_usage()
    example_6_fusion_engine()
    example_7_music_theory()
    example_8_multi_track_arrangement()
    
    print("=" * 60)
    print("  🎉 All examples completed successfully!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    run_all_examples()
