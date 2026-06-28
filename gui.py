import tkinter as tk
from tkinter import ttk, scrolledtext
import threading
from utils import *
from voice_control import VoiceAssistant
import schedule
import pygame
import pyttsx3
import speech_recognition as sr


class VirtualRoomApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Virtual Room Control")
        self.root.geometry("400x600")
        self.buttons = {}
        for device in device_states.keys():
            btn = ttk.Button(root, text=f"{device.capitalize()} {'ON' if device_states[device] else 'OFF'}", 
                            command=lambda d=device: self.toggle_device(d))
            btn.pack(pady=5)
            self.buttons[device] = btn

        self.temp_label = ttk.Label(root, text=f"Temperature: {room_temperature}°C")
        self.temp_label.pack(pady=5)

        self.humidity_label = ttk.Label(root, text=f"Humidity: {room_humidity}%")
        self.humidity_label.pack(pady=5)

        self.temp_entry = ttk.Entry(root)
        self.temp_entry.pack(pady=5)
        self.temp_entry.insert(0, "Set temp (16-30)")

        self.set_temp_btn = ttk.Button(root, text="Set Temperature", command=self.set_temperature)
        self.set_temp_btn.pack(pady=5)

        self.humidity_entry = ttk.Entry(root)
        self.humidity_entry.pack(pady=5)
        self.humidity_entry.insert(0, "Set humidity (30-70)")

        self.set_humidity_btn = ttk.Button(root, text="Set Humidity", command=self.set_humidity)
        self.set_humidity_btn.pack(pady=5)

        self.auto_btn = ttk.Button(root, text="Auto Mode Off", command=self.toggle_auto_mode)
        self.auto_btn.pack(pady=10)

        self.voice_btn = ttk.Button(root, text="Voice On", command=self.toggle_voice)
        self.voice_btn.pack(pady=10)

        self.schedule_entry = ttk.Entry(root)
        self.schedule_entry.pack(pady=5)
        self.schedule_entry.insert(0, "e.g., 'light on at 21:50'")

        self.schedule_btn = ttk.Button(root, text="Schedule", command=self.schedule_task)
        self.schedule_btn.pack(pady=5)

        self.status_label = ttk.Label(root, text="Status: Idle")
        self.status_label.pack(pady=10)

        self.log_text = scrolledtext.ScrolledText(root, width=40, height=10)
        self.log_text.pack(pady=10)

        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.engine = pyttsx3.init()
        self.listening = False

        self.update_ui()
        threading.Thread(target=self.auto_control, daemon=True).start()
        threading.Thread(target=self.run_scheduler, daemon=True).start()

    def toggle_device(self, device):
        global room_temperature, room_humidity
        device_states[device] = not device_states[device]
        if device == 'ac' and device_states[device]:
            room_temperature -= 1
            room_humidity -= 2
        elif device == 'fan' and device_states[device]:
            room_temperature -= 0.5
            room_humidity -= 1
        elif device == 'heater' and device_states[device]:
            room_temperature += 1
            room_humidity -= 1
        elif device == 'humidifier' and device_states[device]:
            room_humidity += 2
        log_action(f"{device.capitalize()} toggled {'on' if device_states[device] else 'off'}")
        self.update_ui()

    def set_temperature(self):
        global room_temperature, target_temp
        try:
            temp = int(self.temp_entry.get())
            if 16 <= temp <= 30:
                room_temperature = temp
                target_temp = temp
                log_action(f"Temperature set to {temp}°C")
                self.status_label.config(text=f"Status: Temp set to {temp}°C")
                self.update_ui()
            else:
                self.status_label.config(text="Status: Temp must be 16-30°C")
        except ValueError:
            self.status_label.config(text="Status: Invalid temperature")

    def set_humidity(self):
        global room_humidity, target_humidity
        try:
            humidity = int(self.humidity_entry.get())
            if 30 <= humidity <= 70:
                room_humidity = humidity
                target_humidity = humidity
                log_action(f"Humidity set to {humidity}%")
                self.status_label.config(text=f"Status: Humidity set to {humidity}%")
                self.update_ui()
            else:
                self.status_label.config(text="Status: Humidity must be 30-70%")
        except ValueError:
            self.status_label.config(text="Status: Invalid humidity")

    def toggle_auto_mode(self):
        global auto_mode
        auto_mode = not auto_mode
        self.auto_btn.config(text=f"Auto Mode {'On' if auto_mode else 'Off'}")
        log_action(f"Auto mode {'enabled' if auto_mode else 'disabled'}")
        self.status_label.config(text=f"Status: Auto mode {'on' if auto_mode else 'off'}")

    def auto_control(self):
        while True:
            if auto_mode:
                if room_temperature > target_temp + 1:
                    if not device_states['ac']:
                        self.toggle_device('ac')
                    if not device_states['fan'] and room_temperature > target_temp + 2:
                        self.toggle_device('fan')
                elif room_temperature < target_temp - 1:
                    if not device_states['heater']:
                        self.toggle_device('heater')
                    if device_states['ac']:
                        self.toggle_device('ac')
                    if device_states['fan']:
                        self.toggle_device('fan')
                else:
                    if device_states['ac']:
                        self.toggle_device('ac')
                    if device_states['fan']:
                        self.toggle_device('fan')
                    if device_states['heater']:
                        self.toggle_device('heater')

                if room_humidity > target_humidity + 5:
                    if device_states['humidifier']:
                        self.toggle_device('humidifier')
                elif room_humidity < target_humidity - 5:
                    if not device_states['humidifier']:
                        self.toggle_device('humidifier')
            time.sleep(5)

    def update_ui(self):
        for device, state in device_states.items():
            self.buttons[device].config(text=f"{device.capitalize()} {'ON' if state else 'OFF'}")
        self.temp_label.config(text=f"Temperature: {room_temperature}°C")
        self.humidity_label.config(text=f"Humidity: {room_humidity}%")

    def toggle_voice(self):
        self.listening = not self.listening
        self.voice_btn.config(text="Voice Off" if self.listening else "Voice On")
        if self.listening:
            self.status_label.config(text="Status: Listening...")
            threading.Thread(target=self.listen, daemon=True).start()
        else:
            self.status_label.config(text="Status: Voice Off")

    def listen(self):
        global room_temperature, room_humidity, auto_mode, target_temp, target_humidity
        music_file = "/home/kargan3/Desktop/python project/song.mp3"  # Updated absolute path
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            while self.listening:
                try:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                    command = self.recognizer.recognize_google(audio).lower()
                    response = ""

                    if "what is the time" in command or "what time is it" in command:
                        current_time = datetime.now().strftime("%I:%M %p")
                        response = f"The time is {current_time}"
                    elif "what is the date" in command or "what's the date" in command:
                        current_date = datetime.now().strftime("%B %d, %Y")
                        response = f"The date is {current_date}"
                    elif 'light' in command:
                        self.toggle_device('light')
                        response = f"Light is now {'on' if device_states['light'] else 'off'}"
                    elif 'tv' in command:
                        self.toggle_device('tv')
                        response = f"TV is now {'on' if device_states['tv'] else 'off'}"
                    elif 'ac' in command or 'air conditioner' in command:
                        self.toggle_device('ac')
                        response = f"AC is now {'on' if device_states['ac'] else 'off'}"
                    elif 'fan' in command:
                        self.toggle_device('fan')
                        response = f"Fan is now {'on' if device_states['fan'] else 'off'}"
                    elif 'heater' in command:
                        self.toggle_device('heater')
                        response = f"Heater is now {'on' if device_states['heater'] else 'off'}"
                    elif 'music on' in command:
                        if not device_states['music']:
                            self.toggle_device('music')
                            pygame.mixer.music.load(music_file)  # Load the MP3 file
                            pygame.mixer.music.play()  # Start playback
                            response = "Music is now on, playing your song."
                        else:
                            response = "Music is already on."
                    elif 'music off' in command:
                        if device_states['music']:
                            self.toggle_device('music')
                            pygame.mixer.music.stop()  # Stop playback
                            response = "Music is now off."
                        else:
                            response = "Music is already off."
                    elif 'curtains' in command:
                        self.toggle_device('curtains')
                        response = f"Curtains are now {'open' if device_states['curtains'] else 'closed'}"
                    elif 'humidifier' in command:
                        self.toggle_device('humidifier')
                        response = f"Humidifier is now {'on' if device_states['humidifier'] else 'off'}"
                    elif 'temperature' in command and 'set' in command:
                        try:
                            temp = int(''.join(filter(str.isdigit, command)))
                            if 16 <= temp <= 30:
                                room_temperature = temp
                                target_temp = temp
                                response = f"Temperature set to {temp}°C"
                            else:
                                response = "Temperature must be between 16 and 30°C"
                        except ValueError:
                            response = "Please specify a valid temperature"
                    elif 'humidity' in command and 'set' in command:
                        try:
                            humidity = int(''.join(filter(str.isdigit, command)))
                            if 30 <= humidity <= 70:
                                room_humidity = humidity
                                target_humidity = humidity
                                response = f"Humidity set to {humidity}%"
                            else:
                                response = "Humidity must be between 30 and 70%"
                        except ValueError:
                            response = "Please specify a valid humidity"
                    elif 'auto' in command:
                        self.toggle_auto_mode()
                        response = f"Auto mode is now {'on' if auto_mode else 'off'}"
                    else:
                        response = "I didn’t catch that. Try 'light on', 'what is the time', or 'music on'."
                    
                    log_action(f"Voice command: {command} -> {response}")
                    self.engine.say(response)
                    self.engine.runAndWait()
                    self.update_ui()
                except (sr.UnknownValueError, sr.RequestError, sr.WaitTimeoutError):
                    continue

    def schedule_task(self):
        command = self.schedule_entry.get().lower()
        try:
            parts = command.split(" at ")
            if len(parts) != 2:
                raise ValueError("Invalid format")

            action_part = parts[0].strip()
            time_part = parts[1].strip()

            for device in device_states.keys():
                if device in action_part:
                    if "on" in action_part:
                        state = True
                    elif "off" in action_part:
                        state = False
                    else:
                        raise ValueError("Specify 'on' or 'off'")
                    break
            else:
                raise ValueError("Invalid device")

            time_str = time_part.replace(" ", "").lower()
            if "pm" in time_str or "am" in time_str:
                time_obj = datetime.strptime(time_str, "%I:%M%p")
                time_str = time_obj.strftime("%H:%M")
            else:
                time_obj = datetime.strptime(time_str, "%H:%M")
                time_str = time_obj.strftime("%H:%M")

            schedule.every().day.at(time_str).do(self.toggle_device_with_log, device, state)
            log_action(f"Scheduled: {device.capitalize()} to turn {'on' if state else 'off'} at {time_str}")
            self.status_label.config(text=f"Scheduled {device} at {time_str}")

        except ValueError as e:
            self.status_label.config(text=f"Error: {str(e) or 'Invalid input'}")
            log_action(f"Failed to schedule: {command} - {str(e)}")

    def toggle_device_with_log(self, device, state):
        device_states[device] = state
        log_action(f"Scheduled action: {device.capitalize()} turned {'on' if state else 'off'}")
        self.update_ui()

    def run_scheduler(self):
        while True:
            schedule.run_pending()
            time.sleep(1)
