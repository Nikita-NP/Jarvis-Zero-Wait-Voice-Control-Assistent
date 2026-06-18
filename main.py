"""Entry point for JARVIS Desktop Voice Assistant."""

from jarvis_assistant.assistant import JarvisAssistant


def main() -> None:
    """Start the JARVIS assistant."""
    assistant = JarvisAssistant()
    assistant.run()


if __name__ == "__main__":
    main()
