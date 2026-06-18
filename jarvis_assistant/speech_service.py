"""Speech recognition and text-to-speech utilities."""

from __future__ import annotations

import speech_recognition as sr
import pyttsx3

from .config import Settings


class SpeechService:
    """Handles microphone input and voice output."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()

    def talk(self, text: str) -> None:
        """Speak the given text and also print it in the terminal."""
        print(f"Jarvis: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(
        self,
        silent_mode: bool = False,
        timeout: int | None = None,
        phrase_time_limit: int = 6,
    ) -> str | None:
        """
        Listen to the user's voice command and convert it to lowercase text.

        In silent mode, the assistant only returns commands containing 'start'.
        """
        try:
            with sr.Microphone() as source:
                if silent_mode:
                    print("Listening silently for 'start' command...")
                else:
                    print("Listening...")

                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit,
                )

            command = self.recognizer.recognize_google(
                audio,
                language=self.settings.listen_language,
            ).lower()
            print(f"User: {command}")

            if silent_mode and "start" not in command:
                return None

            return command

        except sr.UnknownValueError:
            if not silent_mode:
                self.talk("I could not understand. Please say that again.")
            return None

        except sr.RequestError:
            self.talk("Speech recognition service is unavailable. Please check your internet connection.")
            return None

        except sr.WaitTimeoutError:
            return None
