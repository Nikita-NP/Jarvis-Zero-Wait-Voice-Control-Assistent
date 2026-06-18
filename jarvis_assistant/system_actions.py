"""System-level actions such as opening apps, taking screenshots, and snapshots."""

from __future__ import annotations

from pathlib import Path
import datetime
import os
import platform
import subprocess
import webbrowser
from urllib.parse import quote_plus

import cv2
import pyautogui

from .config import Settings, WEBSITES, WINDOWS_APPS


def open_path(path_or_uri: str | Path) -> None:
    """Open a file, folder, application, or URI on the current operating system."""
    target = str(path_or_uri)

    if platform.system().lower().startswith("windows"):
        os.startfile(target)  # type: ignore[attr-defined]
    elif platform.system().lower() == "darwin":
        subprocess.Popen(["open", target])
    else:
        subprocess.Popen(["xdg-open", target])


class SystemActions:
    """Performs desktop-related actions."""

    def __init__(self, settings: Settings, talk) -> None:
        self.settings = settings
        self.talk = talk

    def open_application_or_website(self, command: str) -> None:
        """Open an installed application or a website based on the command."""
        app_or_site = command.replace("open", "", 1).strip()
        if not app_or_site:
            self.talk("Please tell me what to open.")
            return

        normalized = app_or_site.lower().strip()

        try:
            if normalized in WINDOWS_APPS:
                open_path(WINDOWS_APPS[normalized])
                self.talk(f"{normalized} has been opened.")
                return

            if normalized in WEBSITES:
                webbrowser.open(WEBSITES[normalized])
                self.talk(f"Opening {normalized}.")
                return

            # If user says "open example", try opening example.com
            guessed_url = f"https://{normalized.replace(' ', '')}.com"
            webbrowser.open(guessed_url)
            self.talk(f"Opening {normalized} website.")

        except Exception as error:
            self.talk(f"Sorry, I could not open {app_or_site}. Error: {error}")

    def google_search(self, query: str) -> None:
        """Open a Google search result page."""
        if not query:
            self.talk("Please tell me what you want to search.")
            return

        url = f"https://www.google.com/search?q={quote_plus(query)}"
        webbrowser.open(url)
        self.talk(f"Searching Google for {query}.")

    def youtube_search(self, query: str) -> None:
        """Open YouTube search results for a given query."""
        if not query:
            self.talk("Please tell me the video or song name.")
            return

        url = f"https://www.youtube.com/results?search_query={quote_plus(query)}"
        webbrowser.open(url)
        self.talk(f"Searching YouTube for {query}.")

    def take_screenshot(self) -> None:
        """Take a screenshot and save it."""
        try:
            self.settings.screenshot_directory.mkdir(parents=True, exist_ok=True)
            filename = f"screenshot_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.png"
            screenshot_path = self.settings.screenshot_directory / filename

            screenshot = pyautogui.screenshot()
            screenshot.save(screenshot_path)

            self.talk(f"Screenshot saved at {screenshot_path}.")

        except Exception as error:
            self.talk(f"Sorry, I could not take a screenshot. Error: {error}")

    def take_snapshot(self) -> None:
        """Take a camera snapshot and save it."""
        try:
            self.settings.snapshot_directory.mkdir(parents=True, exist_ok=True)

            camera = cv2.VideoCapture(0)
            if not camera.isOpened():
                self.talk("Sorry, I could not access the camera.")
                return

            success, frame = camera.read()
            if success:
                filename = f"snapshot_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.png"
                snapshot_path = self.settings.snapshot_directory / filename
                cv2.imwrite(str(snapshot_path), frame)
                self.talk(f"Snapshot saved at {snapshot_path}.")
            else:
                self.talk("Sorry, I could not take the snapshot.")

            camera.release()
            cv2.destroyAllWindows()

        except Exception as error:
            self.talk(f"Sorry, I encountered an error while taking a snapshot. Error: {error}")

    def open_file_explorer(self) -> None:
        """Open File Explorer."""
        try:
            if self.settings.target_directory.exists():
                open_path(self.settings.target_directory)
            else:
                open_path(Path.home())
            self.talk("Opening File Explorer.")
        except Exception as error:
            self.talk(f"Sorry, I could not open File Explorer. Error: {error}")
