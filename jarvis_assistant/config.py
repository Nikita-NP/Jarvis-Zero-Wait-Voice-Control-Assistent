"""Configuration settings for JARVIS."""

from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()


def _env_path(key: str, default: str) -> Path:
    """Read a path from environment variables and convert it into a Path object."""
    return Path(os.getenv(key, default)).expanduser()


def _env_bool(key: str, default: str = "true") -> bool:
    """Read a boolean value from environment variables."""
    value = os.getenv(key, default).strip().lower()
    return value in {"1", "true", "yes", "y", "on"}


@dataclass(frozen=True)
class Settings:
    """Central configuration for the assistant."""

    password: str = os.getenv("JARVIS_PASSWORD", "jarvis")
    target_directory: Path = _env_path("TARGET_DIRECTORY", str(Path.home() / "Downloads" / "testing"))
    music_directory: Path = _env_path("MUSIC_DIRECTORY", str(Path.home() / "Music"))
    screenshot_directory: Path = _env_path("SCREENSHOT_DIRECTORY", str(Path.home() / "Pictures" / "Screenshots"))
    snapshot_directory: Path = _env_path("SNAPSHOT_DIRECTORY", str(Path.home() / "Pictures"))
    listen_language: str = os.getenv("LISTEN_LANGUAGE", "en-in")
    confirm_delete: bool = _env_bool("CONFIRM_DELETE", "true")


WINDOWS_APPS = {
    "notepad": r"C:\Windows\notepad.exe",
    "calculator": "calc.exe",
    "camera": "microsoft.windows.camera:",
    "calendar": "outlookcal:",
    "clock": "ms-clock:",
    "weather": "bingweather:",
    "maps": "bingmaps:",
    "voice recorder": "ms-voicerecorder:",
    "wordpad": "wordpad.exe",
    "file explorer": r"C:\Windows\explorer.exe",
    "explorer": r"C:\Windows\explorer.exe",
}


WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "github": "https://www.github.com",
    "linkedin": "https://www.linkedin.com",
    "gmail": "https://mail.google.com",
    "whatsapp": "https://web.whatsapp.com",
    "chatgpt": "https://chatgpt.com",
}
