# Project Summary

## Project Title

**Next-Gen Desktop Automation with JARVIS: Zero-Wait Voice Control**

## Problem Statement

Many users still depend on keyboard and mouse input for common desktop tasks such as opening applications, searching files, playing media, and capturing screenshots. Existing voice assistants are mostly designed for mobile or smart-home environments and may not provide smooth desktop-level automation.

The goal of this project is to create a personal desktop voice assistant that can perform routine computer tasks through voice commands.

## Proposed Solution

JARVIS is a Python-based voice assistant for desktop automation. It listens to user commands, converts speech to text, identifies the command, executes the required task, and responds using speech.

## Main Objectives

- Build a voice-controlled desktop assistant.
- Reduce manual effort for common desktop tasks.
- Provide fast command execution.
- Improve accessibility for users who prefer hands-free computer control.
- Support file operations, application launching, media playback, screenshots, and snapshots.

## Methodology

1. User gives a voice command through the microphone.
2. The speech recognition module converts the voice into text.
3. The command router analyzes the text command.
4. The related function is called.
5. The desktop action is performed.
6. JARVIS gives a spoken response to the user.

## Core Modules

| Module | Purpose |
|---|---|
| `speech_service.py` | Handles voice input and speech output |
| `command_router.py` | Maps commands to correct functions |
| `file_manager.py` | Creates, searches, opens, and deletes files |
| `media_player.py` | Plays random local music |
| `system_actions.py` | Opens apps/websites and captures screenshots/snapshots |
| `assistant.py` | Controls password verification, greeting, and main loop |
| `config.py` | Stores configurable paths and settings |

## Supported Tasks

- Open Notepad, Calculator, Camera, File Explorer, and other apps
- Open Google, YouTube, GitHub, LinkedIn, Gmail, and other websites
- Create folders
- Search files
- View files
- Delete files with confirmation
- Play random music
- Take screenshot
- Take camera snapshot
- Stop and resume listening mode

## Limitations

- Speech recognition uses an online service, so internet is required.
- The project is mainly tested for Windows.
- Continuous listening may create privacy concerns.
- The system currently supports simple rule-based command matching.
- Advanced NLP and offline speech recognition are future improvements.

## Future Scope

- Offline speech recognition
- Multilingual support
- GUI application
- Better NLP command understanding
- User profile and command history
- Face authentication
- Integration with email, calendar, and productivity tools
