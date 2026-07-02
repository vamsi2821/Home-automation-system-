# Smart Voice Assistant – Home Automation System (Python)

## Overview

Smart Voice Assistant is a Python-based Home Automation System that allows users to control virtual home appliances using voice commands and a graphical user interface (GUI). The project simulates a smart home environment by managing devices, monitoring room conditions, scheduling operations, and providing voice feedback.

The application combines voice recognition, automation, GUI interaction, and a Flask backend to create an interactive smart home experience.

---

## Features

- 🎤 Voice-controlled home automation
- 🖥️ User-friendly Tkinter GUI
- 💡 Control multiple smart home devices
- 🌡️ Automatic temperature and humidity management
- 📅 Schedule devices to turn ON/OFF automatically
- 🎵 Music playback using voice commands
- 🔊 Text-to-Speech responses
- 🌐 Flask REST API for device control
- 📝 Activity logging in `room_log.txt`
- 📊 Real-time room environment simulation

---

## Technologies Used

- Python 3
- Tkinter
- Flask
- SpeechRecognition
- PyAudio
- pyttsx3
- pygame
- schedule
- requests
- BeautifulSoup4
- pyautogui

---

## Smart Devices

The system supports the following virtual devices:

- Light
- Fan
- Air Conditioner (AC)
- TV
- Heater
- Music Player
- Curtains
- Humidifier

---

## Project Structure

```
Smart-Voice-Assistant/
│── app.py
│── gui.py
│── server.py
│── utils.py
│── voice_control.py
│── room_log.txt
│── requirements.txt
│── README.md
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd Smart-Voice-Assistant
```

### Install dependencies

```bash
pip install -r requirements.txt
```

If needed, install packages manually:

```bash
pip install Flask SpeechRecognition pyttsx3 PyAudio pygame schedule requests beautifulsoup4 pyautogui
```

---

## Running the Project

Start the application using:

```bash
python app.py
```

The application will automatically:

- Launch the Tkinter GUI
- Start the Flask backend
- Enable voice assistant
- Begin room environment simulation

---

## Voice Commands

Example voice commands:

- Turn on the light
- Turn off the fan
- Turn on the TV
- Turn off the AC
- Set temperature to 24 degrees
- Set humidity to 60%
- Enable Auto Mode
- Play music
- Stop music
- What is today's date?
- What is the current time?

---

## Auto Mode

Auto Mode automatically controls:

- Air Conditioner
- Fan
- Heater
- Humidifier

based on the target room temperature and humidity.

---

## Flask API

The application provides REST API endpoints to:

- Retrieve device status
- Turn devices ON/OFF
- Monitor room conditions

---

## Activity Logging

All important events are stored in:

```
room_log.txt
```

The log includes:

- Voice commands
- Device status changes
- Temperature updates
- Humidity updates
- Scheduled tasks
- System events

---

## Requirements

- Python 3.9 or later
- Working Microphone
- Speaker or Headphones
- Internet connection (for Speech Recognition)

---

## Future Enhancements

- IoT hardware integration
- Mobile application
- User authentication
- Cloud connectivity
- AI-powered voice assistant
- Smart energy monitoring

---

## Platform Support

This project is compatible with the following operating systems:

- Windows
- Linux
- macOS

Before running the application, ensure that:
- Python 3.9 or later is installed.
- All required dependencies from `requirements.txt` are installed.
- A working microphone and speaker/headphones are available for voice interaction.
- An internet connection is available for Speech Recognition functionality.


## Author

**Yekkanti Vamsi Krishna Reddy**

GitHub: https://github.com/https://github.com/vamsi2821

---

## License

This project is developed for educational and learning purposes.
