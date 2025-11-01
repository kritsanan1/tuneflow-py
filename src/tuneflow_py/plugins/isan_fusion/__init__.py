"""
IsanFusion Composer Agent

An advanced AI music creator trained to analyze and recreate the musical styles
of traditional Isan instruments (Phin, Khaen, Mor Lam) and blend them into
modern international genres like pop, jazz, EDM, and lo-fi.

Author: GenSpark AI
Version: 1.0.0
"""

from .isan_fusion_plugin import IsanFusionPlugin
from .instruments import PhinGenerator, KhaenGenerator, MorLamGenerator
from .fusion_engine import GenreFusionEngine
from .music_theory import IsanMusicTheory

__all__ = [
    'IsanFusionPlugin',
    'PhinGenerator',
    'KhaenGenerator', 
    'MorLamGenerator',
    'GenreFusionEngine',
    'IsanMusicTheory'
]

__version__ = '1.0.0'
