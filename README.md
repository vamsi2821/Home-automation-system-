# Smart Voice Assistant – Home Automation System (Python)

This project is a simple Home Automation System implemented in Python. It allows users to control virtual home appliances using voice commands and a graphical user interface (GUI). The system simulates a smart home environment by managing devices, monitoring room conditions, scheduling operations, and providing voice feedback.

It supports:

**Voice Control:** Control home appliances using voice commands with SpeechRecognition and receive responses using Text-to-Speech (pyttsx3).

**GUI Functionalities:** Control devices manually through a Tkinter-based graphical user interface.

**Device Automation:** Manage multiple virtual smart devices such as Light, TV, AC, Fan, Heater, Music Player, Curtains, and Humidifier.

**Auto Mode:** Automatically controls AC, Fan, Heater, and Humidifier based on the target room temperature and humidity.

**Environment Monitoring:** Simulates room temperature and humidity and allows users to modify environmental settings.

**Task Scheduling:** Schedule appliances to turn ON or OFF automatically at a specified time.

**Music Control:** Play and stop music using voice commands.

**Flask Backend:** Provides REST API endpoints to retrieve device states and control appliances.

**Voice Assistant:** Supports commands such as turning devices ON/OFF, setting temperature and humidity, checking date and time, enabling Auto Mode, and controlling music.

**File Handling:** Stores all device activities, voice commands, and system events in a log file (`room_log.txt`).

---

# Requirements

* Python 3.9 or later
* Tkinter
* Flask
* SpeechRecognition
* PyAudio
* pyttsx3
* pygame
* schedule
* requests
* beautifulsoup4
* pyautogui

---

# Setup and Installation

## Clone or Download the Project

Ensure that the project directory contains the following key files:

* app.py
* gui.py
* server.py
* utils.py
* voice_control.py
* room_log.txt
* requirements.txt

---

## Install Dependencies

Open the Terminal or Command Prompt and navigate to the project directory.

Install the required Python packages using:

```bash
pip install -r requirements.txt
```

Or install the libraries manually:

```bash
pip install Flask
pip install SpeechRecognition
pip install pyttsx3
pip install PyAudio
pip install pygame
pip install schedule
pip install requests
pip install beautifulsoup4
pip install pyautogui
```

**Note:** Tkinter is included with most standard Python installations. If it is missing, install the appropriate Tkinter package for your operating system.

---

# Build Instructions

Open the Terminal or Command Prompt and navigate to the project directory:

```bash
cd "Home_Automation_System/"
```

Run the application using:

```bash
python app.py
```

The application automatically:

* Starts the Flask backend server.
* Launches the Tkinter GUI.
* Starts the room environment simulation.
* Enables voice-controlled smart home automation.

---

# Voice Assistant Setup

The application uses your computer's microphone for recognizing voice commands.

Ensure that:

* A working microphone is connected.
* Internet connectivity is available for Speech Recognition.
* Speaker or headphones are available for Text-to-Speech responses.Ride Sharing App (C++)

  This project is a simple ride sharing application implemented in C++. It supports:

  * **Admin Functionalities:** Managing user and driver details and viewing trip information.
  * **User Functionalities:** User/driver signup, login, and ride booking.
  * **Ride Booking:** Displays available drivers, calculates fares with discounts, and processes payments (via cash or online).
  * **Distance Calculation:** Uses a Maps API (via cURL) combined with the [nlohmann/json](https://github.com/nlohmann/json) library for geocoding and distance matrix operations.
  * **File Handling:** Stores credentials, driver lists, and trip details in text files.

  ## Requirements

  * **C++17 or later**
  * [cURL](https://curl.se/) library
  * [nlohmann/json](https://github.com/nlohmann/json) header-only JSON library

  > **Note:** The JSON library is included as a header file (`include/json.hpp`) in this project. If you plan to use or update the library independently, ensure that you download the latest version from its [GitHub repository](https://github.com/nlohmann/json).

  ## Setup and Installation

  1. **Clone or Download the Project:**

     * Ensure that the project directory contains the following key files:

       * `Ride_Booking_App.cpp`
       * `UserAccount.h`
       * `BookRide.h`
       * `distance.h`
       * `include/json.hpp` *(nlohmann/json header-only library)*
       * `path.txt` *(Build instructions and API key configuration)*
  2. **Install Dependencies on Mac:**

     * **cURL:** You can install cURL using Homebrew if not already available:

       ```
       brew install curl
       ```
     * **JSON Library:** Since the JSON parser is header-only and already included in the repository (under the `include` folder), no separate installation is necessary. However, ensure that the include path is correctly set when compiling.
  3. **Build Instructions:**

     * Open the Terminal and navigate to the project directory:

       ```
       cd "/Users/Desktop/Ride Sharing App(c++)/"
       ```
     * Compile the project with the following command. The `-I` flag should point to the directory containing `json.hpp` if it is not in your system include paths.

       ```
       g++ -std=c++17 Ride_Booking_App.cpp -o Ride_booking_App -I/usr/local/include -L/usr/local/lib -lcurl
       ```

       > **Tip:** If you are using the included version of nlohmann/json, you might update the include path to point to your local `include` folder:
       >
       > ```
       > g++ -std=c++17 Ride_Booking_App.cpp -o Ride_booking_App -I"./include" -L/usr/local/lib -lcurl
       > ```
  4. **Run the Application:**

     * Execute the compiled binary:

       ```
       ./Ride_booking_App
       ```

  ## API Key and Maps API Setup

  * The project uses a Maps API for geolocation services. The API key is defined in the source files (e.g., in `distance.h` and `path.txt`).
  * **Configuration:**

    * Update the placeholder URL and API key in your source code if necessary.
    * Ensure that your API key has the appropriate permissions for geocoding and distance matrix requests.

  ## Project File Structure

  * **Ride_Booking_App.cpp:** Main application entry point.
  * **UserAccount.h:** Classes for user and admin account management.
  * **BookRide.h:** Classes for ride booking logic, payment processing, and fare calculation.
  * **distance.h:** Functions using cURL and nlohmann/json to interact with the Maps API.
  * **include/json.hpp:** Header-only JSON parser (nlohmann/json).
  * **path.txt:** Contains build instructions, API key, and endpoint URLs.

  ## Additional Notes

  * **JSON Library Setup:**
    The [nlohmann/json](https://github.com/nlohmann/json) library is header-only and requires no additional linking. Simply include `json.hpp` in your project as done in `distance.h`. If you later wish to update the JSON library, replace this header with the latest version from its GitHub repository.
  * **cURL and API Communication:**
    The project uses cURL to send HTTP requests to the Maps API. Ensure you have the cURL development package installed and correctly linked during compilation.
  * **Platform Specifics (Mac):**
    The provided build instructions and terminal commands are specific to macOS. Adjust paths accordingly for different environments.

---

# Project File Structure

**app.py:** Main application entry point.

**gui.py:** Tkinter graphical user interface for controlling smart devices.

**server.py:** Flask backend providing API endpoints for device control and monitoring.

**utils.py:** Utility functions including device management, environment simulation, scheduling, and activity logging.

**voice_control.py:** Handles voice recognition and voice assistant functionality.

**room_log.txt:** Stores activity logs including device actions and voice commands.

**requirements.txt:** List of required Python libraries.

---

# Additional Notes

## Voice Recognition

The project uses the SpeechRecognition library to capture voice commands through the system microphone.

## Text-to-Speech

The pyttsx3 library is used to provide spoken feedback after executing commands.

## Environment Simulation

The application continuously simulates room temperature and humidity values. Auto Mode automatically adjusts supported appliances to maintain the desired environment.

## Scheduling

Users can schedule devices to turn ON or OFF automatically using simple commands such as:

* Light on at 09:00 PM
* Fan off at 10:30 PM

## Activity Logging

Every user action, voice command, device state change, and scheduled operation is stored in the `room_log.txt` file for future reference.

## Flask API

The application includes a lightweight Flask server that exposes endpoints for retrieving the current room state and controlling devices programmatically.

---

# Platform Support

The project can be executed on:

* Windows
* Linux
* macOS

Ensure that Python, microphone drivers, and all required Python packages are installed before running the application.
