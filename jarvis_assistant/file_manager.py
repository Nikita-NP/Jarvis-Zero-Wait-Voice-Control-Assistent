"""File management features for JARVIS."""

from __future__ import annotations

from pathlib import Path

from .config import Settings
from .system_actions import open_path


class FileManager:
    """Creates, searches, opens, and deletes files/folders."""

    def __init__(self, settings: Settings, talk) -> None:
        self.settings = settings
        self.talk = talk

    def _ensure_target_directory(self) -> None:
        """Create the target directory if it does not already exist."""
        self.settings.target_directory.mkdir(parents=True, exist_ok=True)

    def create_folder(self, folder_name: str) -> None:
        """Create a folder inside the target directory."""
        folder_name = folder_name.strip()
        if not folder_name:
            self.talk("Please provide a valid folder name.")
            return

        try:
            self._ensure_target_directory()
            folder_path = self.settings.target_directory / folder_name

            if folder_path.exists():
                self.talk(f"Folder '{folder_name}' already exists.")
            else:
                folder_path.mkdir(parents=True)
                self.talk(f"Folder '{folder_name}' created successfully.")

        except Exception as error:
            self.talk(f"Sorry, I could not create the folder. Error: {error}")

    def _find_matching_files(self, file_name: str) -> list[Path]:
        """Find files containing the given name inside the target directory."""
        self._ensure_target_directory()
        matches: list[Path] = []

        for path in self.settings.target_directory.rglob("*"):
            if path.is_file() and file_name.lower() in path.name.lower():
                matches.append(path)

        return matches

    def locate_file(self, file_name: str) -> None:
        """Search for a file and speak the result."""
        file_name = file_name.strip()
        if not file_name:
            self.talk("Please provide a file name to search.")
            return

        try:
            matches = self._find_matching_files(file_name)

            if not matches:
                self.talk(f"No file matching '{file_name}' was found.")
                return

            self.talk(f"Found {len(matches)} matching file or files.")
            for match in matches[:5]:
                self.talk(f"{match.name} is located in {match.parent}")

            if len(matches) > 5:
                self.talk("Only the first five matches are spoken.")

        except Exception as error:
            self.talk(f"Sorry, I could not search the file. Error: {error}")

    def view_file(self, file_name: str) -> None:
        """Open the first matching file."""
        file_name = file_name.strip()
        if not file_name:
            self.talk("Please provide a file name to open.")
            return

        try:
            matches = self._find_matching_files(file_name)

            if not matches:
                self.talk(f"No file matching '{file_name}' was found.")
                return

            open_path(matches[0])
            self.talk(f"Opening {matches[0].name}.")

        except Exception as error:
            self.talk(f"Sorry, I could not open the file. Error: {error}")

    def delete_file(self, file_name: str, confirm_callback=None) -> None:
        """Delete the first matching file after confirmation."""
        file_name = file_name.strip()
        if not file_name:
            self.talk("Please provide a file name to delete.")
            return

        try:
            matches = self._find_matching_files(file_name)

            if not matches:
                self.talk(f"No file matching '{file_name}' was found.")
                return

            file_to_delete = matches[0]

            if self.settings.confirm_delete and confirm_callback:
                confirmed = confirm_callback(f"Are you sure you want to delete {file_to_delete.name}?")
                if not confirmed:
                    self.talk("Delete cancelled.")
                    return

            file_to_delete.unlink()
            self.talk(f"File '{file_to_delete.name}' deleted successfully.")

        except Exception as error:
            self.talk(f"Sorry, I could not delete the file. Error: {error}")
