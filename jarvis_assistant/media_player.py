"""Music playback feature for JARVIS."""

from __future__ import annotations

import random

from .config import Settings
from .system_actions import open_path


class MediaPlayer:
    """Plays local music files."""

    SUPPORTED_FORMATS = (".mp3", ".wav", ".m4a", ".flac")

    def __init__(self, settings: Settings, talk) -> None:
        self.settings = settings
        self.talk = talk

    def play_random_music(self) -> None:
        """Play a random song from the configured music directory."""
        try:
            if not self.settings.music_directory.exists():
                self.talk("Sorry, the music directory does not exist.")
                return

            music_files = [
                path for path in self.settings.music_directory.iterdir()
                if path.is_file() and path.suffix.lower() in self.SUPPORTED_FORMATS
            ]

            if not music_files:
                self.talk("No music files were found in the music directory.")
                return

            selected_song = random.choice(music_files)
            open_path(selected_song)
            self.talk(f"Playing {selected_song.name}.")

        except Exception as error:
            self.talk(f"Sorry, I could not play music. Error: {error}")
