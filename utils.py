import random, time, threading
from datetime import datetime
import schedule

# Global states
device_states = {
    'light': False, 'tv': False, 'ac': False, 'fan': False, 
    'heater': False, 'music': False, 'curtains': False, 'humidifier': False
}
room_temperature = 22
room_humidity = 50
auto_mode = False
target_temp = 22
target_humidity = 50
app_gui = None

def log_action(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    if app_gui:
        app_gui.log_text.insert('end', log_entry)
        app_gui.log_text.see('end')
    with open("room_log.txt", "a") as f:
        f.write(log_entry)

def simulate_environment():
    global room_temperature, room_humidity
    while True:
        if not any([device_states['ac'], device_states['fan'], device_states['heater'], device_states['humidifier']]):
            room_temperature += random.uniform(-0.1, 0.1)
            room_humidity += random.uniform(-0.2, 0.2)
        room_temperature = max(16, min(30, room_temperature))
        room_humidity = max(30, min(70, room_humidity))
        time.sleep(10)

def handle_voice_command(gui, command, music_file):
    import pygame
    from datetime import datetime
    global room_temperature, room_humidity, target_temp, target_humidity, auto_mode
    response = ""

    if "time" in command:
        response = f"The time is {datetime.now().strftime('%I:%M %p')}"
    elif "date" in command:
        response = f"The date is {datetime.now().strftime('%B %d, %Y')}"
    elif "light" in command:
        gui.toggle_device('light')
        response = f"Light {'on' if device_states['light'] else 'off'}"
    elif "music on" in command:
        if not device_states['music']:
            gui.toggle_device('music')
            pygame.mixer.music.load(music_file)
            pygame.mixer.music.play()
            response = "Playing music."
    elif "music off" in command:
        pygame.mixer.music.stop()
        gui.toggle_device('music')
        response = "Music stopped."
    elif "auto" in command:
        gui.toggle_auto_mode()
        response = f"Auto mode {'on' if auto_mode else 'off'}"
    else:
        response = "I didn’t catch that."

    log_action(f"Voice: {command} -> {response}")
    gui.update_ui()
    return response

def set_temperature_ui(gui):
    global room_temperature, target_temp
    try:
        temp = int(gui.temp_entry.get())
        if 16 <= temp <= 30:
            room_temperature = temp
            target_temp = temp
            log_action(f"Temperature set to {temp}°C")
            gui.status_label.config(text=f"Temperature set to {temp}°C")
            gui.update_ui()
        else:
            gui.status_label.config(text="Temperature must be 16-30°C")
    except:
        gui.status_label.config(text="Invalid temperature")

def set_humidity_ui(gui):
    global room_humidity, target_humidity
    try:
        humidity = int(gui.humidity_entry.get())
        if 30 <= humidity <= 70:
            room_humidity = humidity
            target_humidity = humidity
            log_action(f"Humidity set to {humidity}%")
            gui.status_label.config(text=f"Humidity set to {humidity}%")
            gui.update_ui()
        else:
            gui.status_label.config(text="Humidity must be 30-70%")
    except:
        gui.status_label.config(text="Invalid humidity")

def toggle_auto_mode_ui(gui):
    global auto_mode
    auto_mode = not auto_mode
    gui.auto_btn.config(text=f"Auto Mode {'On' if auto_mode else 'Off'}")
    log_action(f"Auto mode {'enabled' if auto_mode else 'disabled'}")
    gui.status_label.config(text=f"Auto mode {'on' if auto_mode else 'off'}")

def auto_control_loop(gui):
    global room_temperature, room_humidity, auto_mode
    while True:
        if auto_mode:
            if room_temperature > target_temp + 1:
                if not device_states['ac']:
                    gui.toggle_device('ac')
            elif room_temperature < target_temp - 1:
                if not device_states['heater']:
                    gui.toggle_device('heater')
        time.sleep(5)

def schedule_task_ui(gui):
    command = gui.schedule_entry.get().lower()
    try:
        parts = command.split(" at ")
        if len(parts) != 2:
            raise ValueError("Invalid format")
        action_part, time_part = parts
        for device in device_states.keys():
            if device in action_part:
                state = "on" in action_part
                break
        schedule.every().day.at(time_part).do(lambda: gui.toggle_device(device))
        log_action(f"Scheduled {device} {'on' if state else 'off'} at {time_part}")
    except Exception as e:
        gui.status_label.config(text=f"Error: {e}")
        log_action(f"Failed to schedule: {command} - {e}")
