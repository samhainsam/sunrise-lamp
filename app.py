#!/usr/bin/env python3
"""
app.py – Webserver + amanecer/atardecer automáticos.

- Amanecer automático: todos los días a las 6:45, 30 min, luces quedan encendidas.
- Atardecer automático: todos los días a las 19:30, 30 min, luces se apagan al final.
- Webserver en http://127.0.0.1:5000 accesible desde el tailnet mediante Tailscale Serve con botones:
    /on, /off, /sunrise, /sunset, /fun
"""

from flask import Flask, render_template, jsonify, request
import threading
import time
from datetime import datetime, timedelta
from leds import (
    all_on,
    all_off,
    sunrise_sequence,
    sunset_sequence,
    fun_rainbow,
    fun_theater_chase,
    reading_mode,
    relax_mode,
    brightness_up,
    brightness_down,
    standard_mode,
    sunrise_demo,
    sunset_demo,
    _current_color,
   _current_brightness,
)
app = Flask(__name__, static_url_path="/lamp-static")
app.config["TEMPLATES_AUTO_RELOAD"] = True
from config import (
    AUTO_SUNRISE_HOUR,
    AUTO_SUNRISE_MINUTE,
    AUTO_SUNRISE_DURATION,
    AUTO_SUNSET_HOUR,
    AUTO_SUNSET_MINUTE,
    AUTO_SUNSET_DURATION,
)

# ================================================

def run_in_thread(func, *args, **kwargs):
    t = threading.Thread(target=func, args=args, kwargs=kwargs)
    t.daemon = True
    t.start()
    return t

def wait_until(hour, minute):
    """Espera hasta la próxima ocurrencia de hour:minute."""
    now = datetime.now()
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if now >= target:
        target += timedelta(days=1)
    seconds = (target - now).total_seconds()
    time.sleep(seconds)

def auto_sunrise_loop():
    """Bucle que lanza el amanecer automático cada día."""
    while True:
        wait_until(AUTO_SUNRISE_HOUR, AUTO_SUNRISE_MINUTE)
        print(f"[{datetime.now():%H:%M}] Lanzando amanecer automático.")
        run_in_thread(sunrise_sequence, duration_sec=AUTO_SUNRISE_DURATION)

def auto_sunset_loop():
    """Bucle que lanza el atardecer automático cada día."""
    while True:
        wait_until(AUTO_SUNSET_HOUR, AUTO_SUNSET_MINUTE)
        print(f"[{datetime.now():%H:%M}] Lanzando atardecer automático.")
        run_in_thread(sunset_sequence, duration_sec=AUTO_SUNSET_DURATION)
@app.route("/status")
def status():
    now = datetime.now()

    return jsonify({
        "current_time": now.strftime("%H:%M:%S"),
        "auto_sunrise": f"{AUTO_SUNRISE_HOUR:02d}:{AUTO_SUNRISE_MINUTE:02d}",
        "auto_sunset": f"{AUTO_SUNSET_HOUR:02d}:{AUTO_SUNSET_MINUTE:02d}",
        "current_color": {
            "r": _current_color[0],
            "g": _current_color[1],
            "b": _current_color[2],
        },
        "brightness": _current_brightness,
    })
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/on")

def on_lights():
    run_in_thread(all_on, color=(255, 200, 150), brightness=180)
    return jsonify({"status": "on"})

@app.route("/off")
def off_lights():
    run_in_thread(all_off)
    return jsonify({"status": "off"})

@app.route("/sunrise")
def sunrise():
    run_in_thread(sunrise_sequence, duration_sec=30*60)
    return jsonify({"status": "sunrise started"})

@app.route("/sunset")
def sunset():
    run_in_thread(sunset_sequence, duration_sec=30*60)
    return jsonify({"status": "sunset started"})

@app.route("/fun")
def fun():
    run_in_thread(fun_rainbow, duration_sec=20)
    return jsonify({"status": "fun mode started"})

@app.route("/theater")
def theater():
    run_in_thread(fun_theater_chase, duration_sec=20)
    return jsonify({"status": "theater chase started"})

@app.route("/reading")
def reading():
    run_in_thread(reading_mode)
    return jsonify({"status": "reading mode"})


@app.route("/relax")
def relax():
    run_in_thread(relax_mode)
    return jsonify({"status": "relax mode"})

@app.route("/brightness/up")
def brightness_up_route():
    value = run_in_thread(brightness_up, step=25)
    return jsonify({"status": "brightness up", "brightness": "updated"})


@app.route("/brightness/down")
def brightness_down_route():
    value = run_in_thread(brightness_down, step=25)
    return jsonify({"status": "brightness down", "brightness": "updated"})


@app.route("/standard")
def standard():
    r = request.args.get("r", 255, type=int)
    g = request.args.get("g", 200, type=int)
    b = request.args.get("b", 150, type=int)
    brightness = request.args.get("brightness", 180, type=int)

    run_in_thread(
        standard_mode,
        r=r,
        g=g,
        b=b,
        brightness=brightness,
    )

    return jsonify({
        "status": "standard mode",
        "color": {"r": r, "g": g, "b": b},
        "brightness": brightness,
    })


@app.route("/sunrise-demo")
def sunrise_demo_route():
    run_in_thread(sunrise_demo, duration_sec=10)
    return jsonify({"status": "sunrise demo started"})


@app.route("/sunset-demo")
def sunset_demo_route():
    run_in_thread(sunset_demo, duration_sec=10)
    return jsonify({"status": "sunset demo started"})

if __name__ == "__main__":
    # Lanzar hilos para amanecer y atardecer automáticos
    run_in_thread(auto_sunrise_loop)
    run_in_thread(auto_sunset_loop)

    print("Iniciando webserver en http://127.0.0.1:5000")
    print(f"Amanecer automático: {AUTO_SUNRISE_HOUR:02d}:{AUTO_SUNRISE_MINUTE:02d}")
    print(f"Atardecer automático: {AUTO_SUNSET_HOUR:02d}:{AUTO_SUNSET_MINUTE:02d}")

    # Iniciar Flask
    app.run(host="127.0.0.1", port=5000, debug=False)
