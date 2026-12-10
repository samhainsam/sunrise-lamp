"""
leds.py – Funciones de control de la tira WS2812B para:
- Encender (Turn on)
- Apagar (Turn off)
- Amanecer (sunrise)
- Atardecer (sunset)
- Modo divertido (fun)
- Modo cine (fun_theater)
- Lectura (reading)
"""

import time
import threading 
from rpi_ws281x import Color, Adafruit_NeoPixel

# ================= CONFIGURACIÓN =================

# Color cálido para amanecer
SUNRISE_R = 255
SUNRISE_G = 140
SUNRISE_B = 40

# Color atardecer (puedes ajustarlo)
SUNSET_R = 255
SUNSET_G = 100
SUNSET_B = 30
from config import (
    LED_COUNT,
    LED_PIN,
    LED_FREQ_HZ,
    LED_DMA,
    LED_BRIGHTNESS_MAX,
    LED_INVERT,
)
# ================================================

_strip = None
_current_color = (255, 200, 150)
_current_brightness = 180
_led_lock = threading.Lock()
_stop_event = threading.Event()

def get_strip():
    """Devuelve el objeto de la tira, creándolo si es necesario."""
    global _strip
    if _strip is None:
        _strip = Adafruit_NeoPixel(
            LED_COUNT,
            LED_PIN,
            LED_FREQ_HZ,
            LED_DMA,
            LED_INVERT,
            LED_BRIGHTNESS_MAX,
        )
        _strip.begin()
    return _strip


def all_off():
    """Detiene efectos activos y apaga todos los LEDs."""
    _stop_event.set()

    with _led_lock:
        strip = get_strip()
        strip.setBrightness(0)

        for i in range(LED_COUNT):
            strip.setPixelColor(i, Color(0, 0, 0))

        strip.show()

    _stop_event.clear()

def all_on(color=(255, 255, 255), brightness=200):
    """
    Enciende todos los LEDs en un color fijo.
    color: tupla (R, G, B)
    brightness: 0–255
    """
    strip = get_strip()
    strip.setBrightness(brightness)
    c = Color(color[0], color[1], color[2])
    for i in range(LED_COUNT):
        strip.setPixelColor(i, c)
    strip.show()

def reading_mode():
    """Luz cálida y estable para leer."""
    with _led_lock:
        strip = get_strip()
        strip.setBrightness(150)
        c = Color(255, 180, 100)

        for i in range(LED_COUNT):
            strip.setPixelColor(i, c)

        strip.show()


def relax_mode():
    """Luz suave y tenue para relajarse."""
    with _led_lock:
        strip = get_strip()
        strip.setBrightness(70)
        c = Color(180, 80, 255)

        for i in range(LED_COUNT):
            strip.setPixelColor(i, c)

        strip.show()

def sunrise_sequence(duration_sec=30*60):
    """
    Amanecer: sube el brillo de 0 a 255 en 'duration_sec' segundos,
    con color cálido fijo. Al terminar, deja las luces encendidas.
    """
    strip = get_strip()

    # Apagar los LEDs sin detener efectos activos.
    with _led_lock:
        strip.setBrightness(0)
        for i in range(LED_COUNT):
            strip.setPixelColor(i, Color(0, 0, 0))
        strip.show()

    start_time = time.time()

    while not _stop_event.is_set():
        elapsed = time.time() - start_time

        if elapsed >= duration_sec:
            break

        progress = elapsed / duration_sec
        current_brightness = int(progress * LED_BRIGHTNESS_MAX)

        with _led_lock:
            strip.setBrightness(current_brightness)
            c = Color(SUNRISE_R, SUNRISE_G, SUNRISE_B)

            for i in range(LED_COUNT):
                strip.setPixelColor(i, c)
            strip.show()

        time.sleep(0.5)

    # Asegurar brillo máximo al final.
    with _led_lock:
        strip.setBrightness(LED_BRIGHTNESS_MAX)
        c = Color(SUNRISE_R, SUNRISE_G, SUNRISE_B)

        for i in range(LED_COUNT):
            strip.setPixelColor(i, c)
        strip.show()

def sunset_sequence(duration_sec=30*60):
    """
    Atardecer: parte de brillo máximo y baja a 0 en 'duration_sec' segundos,
    con color cálido. Al terminar, deja las luces apagadas.
    """
    strip = get_strip()

    # Empezar a brillo máximo
    strip.setBrightness(LED_BRIGHTNESS_MAX)
    c = Color(SUNSET_R, SUNSET_G, SUNSET_B)
    for i in range(LED_COUNT):
        strip.setPixelColor(i, c)
    strip.show()

    start_time = time.time()

    while not _stop_event.is_set():

        elapsed = time.time() - start_time
        if elapsed >= duration_sec:
            break

        progress = elapsed / duration_sec  # 0 → 1
        current_brightness = int((1 - progress) * LED_BRIGHTNESS_MAX)

        strip.setBrightness(current_brightness)

        c = Color(SUNSET_R, SUNSET_G, SUNSET_B)
        for i in range(LED_COUNT):
            strip.setPixelColor(i, c)
        strip.show()

        time.sleep(0.5)

    # Apagar al final
    all_off()


def wheel(pos):
    """Genera colores rainbow para efectos divertidos."""
    if pos < 85:
        return Color(pos * 3, 255 - pos * 3, 0)
    elif pos < 170:
        pos -= 85
        return Color(255 - pos * 3, 0, pos * 3)
    else:
        pos -= 170
        return Color(0, pos * 3, 255 - pos * 3)


def fun_rainbow(duration_sec=20, wait_ms=20, iterations=2):
    """
    Efecto divertido: rainbow que recorre toda la tira.
    Dura aprox 'duration_sec' segundos.
    """
    strip = get_strip()
    strip.setBrightness(200)

    start_time = time.time()

    while not _stop_event.is_set():

        elapsed = time.time() - start_time
        if elapsed >= duration_sec:
            break

        for j in range(256):
            for i in range(LED_COUNT):
               if _stop_event.is_set():
                   return
               strip.setPixelColor(i, wheel((i + j) & 255))
            strip.show()
            time.sleep(wait_ms / 1000.0)

            if time.time() - start_time >= duration_sec:
                break


def fun_theater_chase(duration_sec=20, wait_ms=50, iterations=10):
    """
    Efecto divertido: theater chase (tipo luces de cine).
    """
    strip = get_strip()
    strip.setBrightness(200)

    start_time = time.time()

    for _ in range(iterations):
        if time.time() - start_time >= duration_sec:
            break
        for q in range(3):
            if time.time() - start_time >= duration_sec:
                break
            for i in range(0, LED_COUNT, 3):
                strip.setPixelColor(i + q, Color(127, 127, 127))
            strip.show()
            time.sleep(wait_ms / 1000.0)
            if time.time() - start_time >= duration_sec:
                break
            for i in range(0, LED_COUNT, 3):
                strip.setPixelColor(i + q, 0)
def brightness_up(step=25):
    """Sube el brillo de la tira."""
    global _current_brightness

    strip = get_strip()
    _current_brightness = min(255, _current_brightness + step)
    strip.setBrightness(_current_brightness)

    c = Color(_current_color[0], _current_color[1], _current_color[2])

    for i in range(LED_COUNT):
        strip.setPixelColor(i, c)

    strip.show()
    return _current_brightness


def brightness_down(step=25):
    """Baja el brillo de la tira."""
    global _current_brightness

    strip = get_strip()
    _current_brightness = max(0, _current_brightness - step)
    strip.setBrightness(_current_brightness)

    c = Color(_current_color[0], _current_color[1], _current_color[2])

    for i in range(LED_COUNT):
        strip.setPixelColor(i, c)

    strip.show()
    return _current_brightness


def standard_mode(r=255, g=200, b=150, brightness=180):
    """Modo estándar: color y brillo personalizados."""
    global _current_color
    global _current_brightness

    r = max(0, min(255, int(r)))
    g = max(0, min(255, int(g)))
    b = max(0, min(255, int(b)))
    brightness = max(0, min(255, int(brightness)))

    _current_color = (r, g, b)
    _current_brightness = brightness

    strip = get_strip()
    strip.setBrightness(brightness)
    c = Color(r, g, b)

    for i in range(LED_COUNT):
        strip.setPixelColor(i, c)

    strip.show()
def sunrise_demo(duration_sec=10):
    """Demo rápida del amanecer."""
    sunrise_sequence(duration_sec=duration_sec)


def sunset_demo(duration_sec=10):
    """Demo rápida del atardecer."""
    sunset_sequence(duration_sec=duration_sec)
