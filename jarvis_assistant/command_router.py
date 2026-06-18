"""Command routing logic for JARVIS."""

from __future__ import annotations

from .config import Settings
from .file_manager import FileManager
from .media_player import MediaPlayer
from .speech_service import SpeechService
from .system_actions import SystemActions


class CommandRouter:
    """Maps voice commands to assistant actions."""

    def __init__(self, settings: Settings, speech: SpeechService) -> None:
        self.settings = settings
        self.speech = speech
        self.file_manager = FileManager(settings, speech.talk)
        self.media_player = MediaPlayer(settings, speech.talk)
        self.system_actions = SystemActions(settings, speech.talk)

    @staticmethod
    def _clean_command(command: str, phrase: str) -> str:
        """Remove command phrase and return remaining text."""
        return command.replace(phrase, "", 1).strip()

    def _confirm_action(self, message: str) -> bool:
        """Ask the user for voice confirmation."""
        self.speech.talk(f"{message} Say yes to confirm or no to cancel.")
        reply = self.speech.listen(phrase_time_limit=4)
        return bool(reply and "yes" in reply.lower())

    def execute(self, command: str) -> str | None:
        """Execute a user command and return an optional control signal."""
        command = command.lower().strip()

        if not command:
            return None

        if any(word in command for word in ["exit", "quit", "shutdown jarvis"]):
            self.speech.talk("Shutting down Jarvis. Goodbye.")
            return "EXIT"

        if "stop" in command:
            self.speech.talk("Stopping active listening. Say start to resume.")
            return "STOP"

        if "start" in command:
            self.speech.talk("Starting active listening.")
            return "START"

        if "take screenshot" in command or command == "screenshot" or "screenshot" in command:
            self.system_actions.take_screenshot()
            return None

        if "take snapshot" in command or "snapshot" in command or "take photo" in command:
            self.system_actions.take_snapshot()
            return None

        if "play music" in command or command == "music" or "random music" in command:
            self.media_player.play_random_music()
            return None

        if "youtube" in command and ("play" in command or "search" in command):
            query = (
                command.replace("play", "")
                .replace("search", "")
                .replace("youtube", "")
                .strip()
            )
            self.system_actions.youtube_search(query)
            return None

        if "google search" in command or "search google" in command:
            query = (
                command.replace("google search", "")
                .replace("search google", "")
                .strip()
            )
            self.system_actions.google_search(query)
            return None

        if command.startswith("create folder"):
            folder_name = self._clean_command(command, "create folder")
            self.file_manager.create_folder(folder_name)
            return None

        if command.startswith("find") or command.startswith("search"):
            file_name = command.replace("find", "", 1).replace("search", "", 1).strip()
            self.file_manager.locate_file(file_name)
            return None

        if command.startswith("view") or command.startswith("open file"):
            file_name = command.replace("view", "", 1).replace("open file", "", 1).strip()
            self.file_manager.view_file(file_name)
            return None

        if command.startswith("delete"):
            file_name = self._clean_command(command, "delete")
            self.file_manager.delete_file(file_name, confirm_callback=self._confirm_action)
            return None

        if command in {"file explorer", "explorer"}:
            self.system_actions.open_file_explorer()
            return None

        if command.startswith("open"):
            self.system_actions.open_application_or_website(command)
            return None

        self.speech.talk(f"Sorry, I could not understand the command: {command}")
        return None
