# Code Explanation

This document explains the project code in simple language.

## 1. `main.py`

This is the starting file of the project.

```python
from jarvis_assistant.assistant import JarvisAssistant
```

It imports the main assistant class and starts the assistant.

Run this file using:

```bash
python main.py
```

---

## 2. `config.py`

This file stores configuration values such as:

- Password
- Target folder path
- Music folder path
- Screenshot folder path
- Snapshot folder path
- Speech recognition language
- Delete confirmation setting

Instead of writing personal paths directly inside the code, the project uses a `.env` file.

This is better for GitHub because private system paths and passwords should not be directly uploaded.

---

## 3. `speech_service.py`

This file handles two important tasks:

### Voice Input

It uses the microphone and `SpeechRecognition` library to convert speech into text.

Example:

```text
User says: open notepad
Converted text: open notepad
```

### Voice Output

It uses `pyttsx3` to speak the assistant's response.

Example:

```text
Jarvis: Opening notepad
```

---

## 4. `assistant.py`

This file controls the main flow of the assistant.

Main responsibilities:

1. Ask for password
2. Greet the user
3. Start listening for commands
4. Send commands to `command_router.py`
5. Stop, start, or exit based on user command

Important improvement:

The original code had a problem where after saying `stop`, the loop did not properly listen for `start`.  
This version fixes that by using silent listening mode.

---

## 5. `command_router.py`

This is the brain of the project.

It checks what the user said and decides which function should run.

Example:

```text
Command: create folder notes
Action: file_manager.create_folder("notes")
```

Another example:

```text
Command: take screenshot
Action: system_actions.take_screenshot()
```

---

## 6. `file_manager.py`

This file handles file-related tasks.

Features:

- Create folder
- Search file
- Open file
- Delete file

For safety, delete command asks for confirmation before deleting a file.

---

## 7. `media_player.py`

This file plays random music from the configured music folder.

Supported formats:

- `.mp3`
- `.wav`
- `.m4a`
- `.flac`

---

## 8. `system_actions.py`

This file handles system-level tasks.

Features:

- Open applications
- Open websites
- Google search
- YouTube search
- Take screenshot
- Take camera snapshot
- Open File Explorer

---

## Complete Execution Flow

```text
python main.py
     |
     v
Password verification
     |
     v
Greeting
     |
     v
Listen to voice command
     |
     v
Convert speech to text
     |
     v
Command router checks command
     |
     v
Related function executes
     |
     v
Jarvis speaks response
```

---

## Example Flow

User says:

```text
create folder project
```

Flow:

1. `speech_service.py` captures voice.
2. Voice becomes text: `create folder project`.
3. `command_router.py` identifies `create folder`.
4. `file_manager.py` creates the folder.
5. JARVIS says: `Folder project created successfully.`
