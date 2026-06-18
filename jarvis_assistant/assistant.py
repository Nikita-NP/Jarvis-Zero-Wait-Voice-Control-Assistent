"""Main assistant loop for JARVIS."""

from __future__ import annotations

import datetime
import getpass

from .command_router import CommandRouter
from .config import Settings
from .speech_service import SpeechService


class JarvisAssistant:
    """Main JARVIS assistant class."""

    def __init__(self) -> None:
        self.settings = Settings()
        self.speech = SpeechService(self.settings)
        self.router = CommandRouter(self.settings, self.speech)
        self.user_name = "User"

    def verify_password(self) -> None:
        """Verify password before allowing the assistant to start."""
        self.speech.talk("Please type the password to proceed.")

        while True:
            entered_password = getpass.getpass("Enter password: ")

            if entered_password == self.settings.password:
                self.speech.talk("Password correct. Welcome.")
                return

            self.speech.talk("Incorrect password. Please try again.")

    def greet_user(self) -> None:
        """Greet the user based on the time of day and ask for their name."""
        hour = datetime.datetime.now().hour

        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"

        self.speech.talk(f"{greeting}. What should I call you?")
        name = self.speech.listen(phrase_time_limit=4)

        if name:
            self.user_name = name
            self.speech.talk(f"Nice to meet you, {self.user_name}. How can I assist you today?")
        else:
            self.speech.talk("I did not catch your name. How can I assist you today?")

    def run(self) -> None:
        """Run the assistant continuously."""
        try:
            self.verify_password()
            self.greet_user()

            listening_mode = True

            while True:
                if listening_mode:
                    command = self.speech.listen(silent_mode=False)
                else:
                    command = self.speech.listen(silent_mode=True)

                if not command:
                    continue

                result = self.router.execute(command)

                if result == "STOP":
                    listening_mode = False
                elif result == "START":
                    listening_mode = True
                elif result == "EXIT":
                    break

        except KeyboardInterrupt:
            self.speech.talk("Jarvis stopped manually. Goodbye.")
