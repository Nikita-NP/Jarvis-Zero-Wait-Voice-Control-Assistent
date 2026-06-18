# Next-Gen Desktop Automation with JARVIS: Zero-Wait Voice Control

A Python-based desktop voice assistant that helps users control common computer tasks using voice commands.  
JARVIS can open applications and websites, manage files, play local music, take screenshots, capture camera snapshots, and respond using text-to-speech.

This repository is prepared from the B.Tech project **“Next-Gen Desktop Automation with JARVIS: Zero-Wait Voice Control”** and includes the research paper, source code, setup guide, command list, and documentation.

---

## Published Research Paper

The project research paper is included here:

```text
docs/research-paper.pdf
```

Paper title: **Next-Gen Desktop Automation with JARVIS: Zero-Wait Voice Control**

Authors:
- Srushty Chintal
- Shravani Kharade
- Nikita Padgilwar

Guide:
- Prof. Nilamadhab Mishra


---

## Project Overview

Traditional desktop interaction depends heavily on keyboard and mouse usage. Existing voice assistants are mostly focused on mobile devices, smart homes, or online services.  
This project focuses on **desktop automation** using voice commands so that users can perform routine tasks faster and with less manual effort.

The assistant listens to the user, converts speech to text, identifies the command, performs the requested action, and gives a spoken response.

---

## Key Features

- Voice-based command recognition
- Text-to-speech response using `pyttsx3`
- Password verification before starting
- Open desktop applications
- Open websites
- Create folders
- Search files
- Open/view files
- Delete files with confirmation
- Play random local music
- Take screenshots
- Capture camera snapshots
- Stop and resume listening mode
- Beginner-friendly modular Python code

---

## Tech Stack

| Area | Technology |
|---|---|
| Programming Language | Python |
| Speech Recognition | SpeechRecognition, Google Web Speech API |
| Text-to-Speech | pyttsx3 |
| Desktop Automation | os, webbrowser, PyAutoGUI |
| Camera Snapshot | OpenCV |
| Secure Password Input | getpass |
| Environment Variables | python-dotenv |

---

## Project Architecture

```text
User Voice Command
        |
        v
Microphone Input
        |
        v
Speech Recognition
        |
        v
Command Router
        |
        +--> Application / Website Opening
        +--> File Management
        +--> Music Playback
        +--> Screenshot Capture
        +--> Camera Snapshot
        |
        v
Text-to-Speech Response
```

---

## Repository Structure

```text
jarvis-zero-wait-voice-control/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
│
├── jarvis_assistant/
│   ├── __init__.py
│   ├── assistant.py
│   ├── command_router.py
│   ├── config.py
│   ├── file_manager.py
│   ├── media_player.py
│   ├── speech_service.py
│   └── system_actions.py
│
├── docs/
│   ├── research-paper.pdf
│   ├── PROJECT_SUMMARY.md
│   ├── CODE_EXPLANATION.md
│   ├── COMMANDS.md
│   └── certificates/
│       └── .gitkeep
│
├── assets/
│   ├── screenshots/
│   │   └── .gitkeep
│   └── snapshots/
│       └── .gitkeep
│
└── tests/
    └── MANUAL_TEST_CASES.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/jarvis-zero-wait-voice-control.git
cd jarvis-zero-wait-voice-control
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

> If `PyAudio` gives an installation error on Windows, install it separately using a compatible wheel or use:
>
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

---

## Configuration

Create a `.env` file by copying `.env.example`.

For Windows Command Prompt:

```bash
copy .env.example .env
```

For PowerShell:

```powershell
Copy-Item .env.example .env
```

Then update the paths in `.env` according to your system.

Example:

```env
JARVIS_PASSWORD=jarvis
TARGET_DIRECTORY=C:\Users\USER\Downloads\testing
MUSIC_DIRECTORY=C:\Users\USER\Music
SCREENSHOT_DIRECTORY=C:\Users\USER\Pictures\Screenshots
SNAPSHOT_DIRECTORY=C:\Users\USER\Pictures
LISTEN_LANGUAGE=en-in
CONFIRM_DELETE=true
```

---

## Run the Project

```bash
python main.py
```

After running, type the password in the terminal.  
Default password:

```text
jarvis
```

Then speak commands such as:

```text
open notepad
open youtube
create folder project files
search report
view resume
take screenshot
take snapshot
play music
stop
start
exit
```

---

## Important Notes

- This project is designed mainly for Windows desktop automation.
- Microphone access is required.
- Internet is required for Google speech recognition.
- Continuous listening can raise privacy concerns, so use it responsibly.
- Do not upload your personal `.env` file to GitHub.
- Add your certificates inside `docs/certificates/`.

---

## Future Enhancements

- Offline speech recognition
- Multilingual support
- GUI dashboard
- More advanced NLP command handling
- Email and calendar automation
- Face authentication
- Smart device integration
- Cross-platform support
- Integration with OpenAI/LLM models

---

## Authors

This project was developed as a B.Tech project by:

- Srushty Chintal
- Shravani Kharade
- Nikita Padgilwar

Guided by:

- Prof. Nilamadhab Mishra

---

## License

This project is licensed under the MIT License.  
You can update the license according to your college/project submission requirements.
