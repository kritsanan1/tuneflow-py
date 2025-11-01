"""
IsanFusion TuneFlow Plugin

Main plugin class that integrates the IsanFusion Composer Agent with TuneFlow.
Allows users to generate Isan-modern fusion music directly in the DAW.
"""

from typing import Any, Dict
from tuneflow_py.base_plugin import TuneflowPlugin
from tuneflow_py.models.song import Song
from tuneflow_py.models.track import Track
from tuneflow_py.models.clip import ClipType
from tuneflow_py.models.note import Note
from tuneflow_py.descriptors.param import ParamDescriptor, WidgetType
from tuneflow_py.descriptors.text import LabelText

from .fusion_engine import GenreFusionEngine
from .music_theory import IsanMusicTheory, IsanScale


class IsanFusionPlugin(TuneflowPlugin):
    """
    IsanFusion Composer Agent Plugin for TuneFlow
    
    Generates music that blends traditional Thai-Isan instruments
    (Phin, Khaen, Mor Lam) with modern international genres.
    """
    
    @staticmethod
    def provider_id() -> str:
        return "genspark-ai"
    
    @staticmethod
    def plugin_id() -> str:
        return "isan-fusion-composer"
    
    @staticmethod
    def params(song: Song) -> Dict[str, ParamDescriptor]:
        """
        Define user input parameters for the plugin.
        """
        return {
            "instrument": {
                "displayName": LabelText(zh_CN="乐器", en="Instrument"),
                "defaultValue": "phin",
                "widget": {
                    "type": WidgetType.Select.value,
                    "config": {
                        "options": [
                            {
                                "label": "Phin (พิณ) - Thai Lute",
                                "value": "phin"
                            },
                            {
                                "label": "Khaen (แคน) - Bamboo Organ",
                                "value": "khaen"
                            },
                            {
                                "label": "Mor Lam (หมอลำ) - Vocal Style",
                                "value": "mor_lam"
                            }
                        ]
                    }
                },
                "description": LabelText(
                    zh_CN="选择传统伊桑乐器",
                    en="Select traditional Isan instrument"
                )
            },
            "genre": {
                "displayName": LabelText(zh_CN="音乐风格", en="Genre"),
                "defaultValue": "lofi",
                "widget": {
                    "type": WidgetType.Select.value,
                    "config": {
                        "options": [
                            {
                                "label": "Pop - Catchy & Modern",
                                "value": "pop"
                            },
                            {
                                "label": "EDM - Electronic Dance",
                                "value": "edm"
                            },
                            {
                                "label": "Lo-Fi - Chill & Nostalgic",
                                "value": "lofi"
                            },
                            {
                                "label": "Jazz - Sophisticated & Improvisational",
                                "value": "jazz"
                            }
                        ]
                    }
                },
                "description": LabelText(
                    zh_CN="选择现代音乐风格",
                    en="Select modern music genre"
                )
            },
            "mood": {
                "displayName": LabelText(zh_CN="情绪", en="Mood"),
                "defaultValue": "dreamy",
                "widget": {
                    "type": WidgetType.Select.value,
                    "config": {
                        "options": [
                            {
                                "label": "Happy - Upbeat & Joyful",
                                "value": "happy"
                            },
                            {
                                "label": "Melancholic - Sad & Reflective",
                                "value": "melancholic"
                            },
                            {
                                "label": "Festive - Celebratory & Energetic",
                                "value": "festive"
                            },
                            {
                                "label": "Dreamy - Calm & Atmospheric",
                                "value": "dreamy"
                            }
                        ]
                    }
                },
                "description": LabelText(
                    zh_CN="选择音乐情绪",
                    en="Select musical mood"
                )
            },
            "bpm": {
                "displayName": LabelText(zh_CN="速度 (BPM)", en="Tempo (BPM)"),
                "defaultValue": 85,
                "widget": {
                    "type": WidgetType.Slider.value,
                    "config": {
                        "minValue": 60,
                        "maxValue": 180,
                        "step": 5
                    }
                },
                "description": LabelText(
                    zh_CN="设置音乐速度 (每分钟拍数)",
                    en="Set music tempo (beats per minute)"
                )
            },
            "key": {
                "displayName": LabelText(zh_CN="调性", en="Key"),
                "defaultValue": "C",
                "widget": {
                    "type": WidgetType.Select.value,
                    "config": {
                        "options": [
                            {"label": "C Major", "value": "C"},
                            {"label": "C Minor", "value": "Cm"},
                            {"label": "D Major", "value": "D"},
                            {"label": "D Minor", "value": "Dm"},
                            {"label": "E Major", "value": "E"},
                            {"label": "E Minor", "value": "Em"},
                            {"label": "F Major", "value": "F"},
                            {"label": "F Minor", "value": "Fm"},
                            {"label": "G Major", "value": "G"},
                            {"label": "G Minor", "value": "Gm"},
                            {"label": "A Major", "value": "A"},
                            {"label": "A Minor", "value": "Am"},
                            {"label": "B Major", "value": "B"},
                            {"label": "B Minor", "value": "Bm"},
                            {"label": "Bb Major", "value": "Bb"},
                            {"label": "Eb Major", "value": "Eb"},
                            {"label": "Ab Major", "value": "Ab"},
                            {"label": "F# Minor", "value": "F#m"},
                        ]
                    }
                },
                "description": LabelText(
                    zh_CN="选择音乐调性",
                    en="Select musical key"
                )
            },
            "duration_bars": {
                "displayName": LabelText(zh_CN="长度 (小节)", en="Duration (Bars)"),
                "defaultValue": 4,
                "widget": {
                    "type": WidgetType.Slider.value,
                    "config": {
                        "minValue": 2,
                        "maxValue": 16,
                        "step": 2
                    }
                },
                "description": LabelText(
                    zh_CN="设置生成音乐的长度 (小节数)",
                    en="Set length of generated music (number of bars)"
                )
            },
            "track_index": {
                "displayName": LabelText(zh_CN="目标轨道", en="Target Track"),
                "defaultValue": 0,
                "widget": {
                    "type": WidgetType.TrackSelector.value,
                    "config": {}
                },
                "description": LabelText(
                    zh_CN="选择要插入音乐的轨道",
                    en="Select track to insert the generated music"
                )
            },
            "insert_position": {
                "displayName": LabelText(zh_CN="插入位置", en="Insert Position"),
                "defaultValue": 0,
                "widget": {
                    "type": WidgetType.Slider.value,
                    "config": {
                        "minValue": 0,
                        "maxValue": 128,
                        "step": 1
                    }
                },
                "description": LabelText(
                    zh_CN="设置插入音乐的起始位置 (拍数)",
                    en="Set starting position for insertion (beats)"
                )
            }
        }
    
    @staticmethod
    def run(song: Song, params: Dict[str, Any]):
        """
        Main plugin execution method.
        
        Args:
            song: The TuneFlow song being edited
            params: User input parameters
        """
        # Extract parameters
        instrument = params.get("instrument", "phin")
        genre = params.get("genre", "lofi")
        mood = params.get("mood", "dreamy")
        bpm = params.get("bpm", 85)
        key = params.get("key", "C")
        duration_bars = params.get("duration_bars", 4)
        track_index = params.get("track_index", 0)
        insert_position = params.get("insert_position", 0)
        
        # Calculate duration in ticks (assuming 480 ticks per quarter note, 4/4 time)
        ticks_per_quarter = song.get_resolution()
        ticks_per_bar = ticks_per_quarter * 4
        duration_ticks = ticks_per_bar * duration_bars
        
        # Create fusion engine
        fusion_engine = GenreFusionEngine(
            instrument=instrument,
            genre=genre,
            mood=mood,
            bpm=bpm,
            key=key
        )
        
        # Generate fusion music
        fusion_result = fusion_engine.generate_fusion(duration_ticks)
        
        # Get target track
        tracks = song.get_tracks()
        if track_index >= len(tracks):
            # Create new track if needed
            track = song.create_track(
                type=Track.MIDI_TRACK,
                index=track_index
            )
            track.set_name(f"IsanFusion - {instrument.capitalize()} ({genre.capitalize()})")
        else:
            track = tracks[track_index]
        
        # Calculate insert position in ticks
        insert_tick = insert_position * ticks_per_quarter
        
        # Create MIDI clip on the track
        clip = track.create_midi_clip(
            clip_start_tick=insert_tick,
            clip_end_tick=insert_tick + duration_ticks,
            insert_at_tick=insert_tick
        )
        
        # Add all generated notes to the clip
        IsanFusionPlugin._add_notes_to_clip(
            clip, fusion_result, insert_tick
        )
        
        # Set song tempo if needed
        if song.get_tempos() is None or len(song.get_tempos()) == 0:
            song.create_tempo_change(tick=0, bpm=bpm)
        
        # Log generation info
        metadata = fusion_result.get('metadata', {})
        print(f"✨ IsanFusion Generated:")
        print(f"   Instrument: {instrument}")
        print(f"   Genre: {genre}")
        print(f"   Mood: {mood}")
        print(f"   Key: {key}")
        print(f"   BPM: {bpm}")
        print(f"   Duration: {duration_bars} bars")
        if 'fusion_concept' in metadata:
            print(f"   Concept: {metadata['fusion_concept']}")
        
        # Get sound design recommendations
        sound_design = fusion_engine.get_sound_design_recommendations()
        print(f"\n🎛️ Sound Design Recommendations:")
        print(f"   Synth Type: {sound_design.get('synth_type', 'N/A')}")
        if 'effects' in sound_design:
            print(f"   Effects: {', '.join(sound_design['effects'])}")
    
    @staticmethod
    def _add_notes_to_clip(clip, fusion_result: Dict, offset_tick: int = 0):
        """
        Add generated notes from fusion result to a MIDI clip.
        
        Args:
            clip: The MIDI clip to add notes to
            fusion_result: Dictionary containing generated notes
            offset_tick: Tick offset for note positioning
        """
        # Collect all note lists from fusion result
        note_lists = []
        
        for key in ['melody', 'lead', 'accompaniment', 'drone', 'pad',
                   'backing', 'bass', 'kick', 'synth_stabs', 'chords',
                   'call', 'response']:
            if key in fusion_result:
                notes = fusion_result[key]
                if isinstance(notes, list) and len(notes) > 0:
                    note_lists.append(notes)
        
        # Add all notes to clip
        for note_list in note_lists:
            for note_data in note_list:
                pitch = note_data['pitch']
                start_tick = note_data['start_tick'] + offset_tick
                duration_ticks = note_data['duration_ticks']
                velocity = note_data['velocity']
                
                # Create note in clip
                clip.create_note(
                    pitch=pitch,
                    velocity=velocity,
                    start_tick=start_tick,
                    end_tick=start_tick + duration_ticks
                )
