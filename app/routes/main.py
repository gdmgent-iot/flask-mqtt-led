from flask import Blueprint, render_template, request, jsonify
from app.services.led import led_on, led_off, led_state

bp = Blueprint('main', __name__)

@bp.get('/')
def index():
    return render_template('index.html', state=led_state())

@bp.post('/led')
def led():
    payload = request.get_json(silent=True) or {}
    action = (payload.get('action') or '').lower()
    if action == 'on':
        led_on()
    elif action == 'off':
        led_off()
    return jsonify(state=led_state())
