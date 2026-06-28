from flask import Flask, jsonify
from utils import device_states, room_temperature, room_humidity, log_action

app = Flask(__name__)

@app.route('/')
def serve_room():
    light_class = 'light-on' if device_states['light'] else ''
    tv_class = 'tv-on' if device_states['tv'] else ''
    ac_class = 'ac-on' if device_states['ac'] else ''
    fan_class = 'fan-spinning' if device_states['fan'] else ''
    heater_class = 'heater-on' if device_states['heater'] else ''
    music_class = 'music-on' if device_states['music'] else ''
    curtains_class = 'curtains-open' if device_states['curtains'] else ''
    humidifier_class = 'humidifier-on' if device_states['humidifier'] else ''
    
    light_btn_class = 'btn-active' if device_states['light'] else ''
    tv_btn_class = 'btn-active' if device_states['tv'] else ''
    ac_btn_class = 'btn-active' if device_states['ac'] else ''
    fan_btn_class = 'btn-active' if device_states['fan'] else ''
    heater_btn_class = 'btn-active' if device_states['heater'] else ''
    music_btn_class = 'btn-active' if device_states['music'] else ''
    curtains_btn_class = 'btn-active' if device_states['curtains'] else ''
    humidifier_btn_class = 'btn-active' if device_states['humidifier'] else ''
    
    return "Flask route needs HTML template"  # Update with render_template if using HTML

@app.route('/toggle/<device>', methods=['GET', 'POST'])
def toggle_device(device):
    global room_temperature, room_humidity
    if device in device_states:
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
        return jsonify({'status': 'success'})
    return jsonify({'error': 'Invalid device'}), 400

@app.route('/state')
def get_state():
    return jsonify({'states': device_states, 'temperature': room_temperature, 'humidity': room_humidity})

def run_flask():
    app.run(debug=False, use_reloader=False, host='0.0.0.0', port=5000)

