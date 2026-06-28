import speech_recognition as sr
import pyttsx3
from datetime import datetime
import pygame
from utils import *

pygame.mixer.init()

class VoiceAssistant:
    def __init__(self, gui):
        self.gui = gui
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.listening = False
        self.music_file = "/home/kargan3/Desktop/python project/song.mp3"

    def toggle_voice(self):
        self.listening = not self.listening
        self.gui.voice_btn.config(text="Voice Off" if self.listening else "Voice On")
        if self.listening:
            self.gui.status_label.config(text="Status: Listening...")
            threading.Thread(target=self.listen, daemon=True).start()
        else:
            self.gui.status_label.config(text="Status: Voice Off")

    def listen(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            while self.listening:
                try:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                    command = self.recognizer.recognize_google(audio).lower()
                    response = handle_voice_command(self.gui, command, self.music_file)
                    self.engine.say(response)
                    self.engine.runAndWait()
                except:
                    continue
