import sondehub
import geodesics
import time
import socket
import json

observer_lat = 42.31621
observer_lon = -71.33476
observer_alt = 80

last_position = None

scheduler_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def on_message(message):
    global last_position

    lat = message.get("lat")
    lon = message.get("lon")
    alt = message.get("alt")

    position = (lat, lon, alt)
    if None in position or position == last_position:
        return

    last_position = position

    print(f'new position: lat: {lat}, lon: {lon}, alt: {alt}')
    azimuth, elevation = geodesics.calculate_azimuth_elevation(observer_lat, observer_lon, lat, lon, observer_alt, alt)

    rotator_packet = {
        "azimuth": round(azimuth),
        "elevation": round(elevation)
    }

    response = json.dumps(rotator_packet)
    response_bytes = response.encode("utf-8")

    print(response)

    scheduler_udp.sendto(response_bytes, ('127.0.0.1', 4321))

stream = sondehub.Stream(on_message=on_message, prefix="amateur", sondes=["W0MXX"])

while 1:
    time.sleep(0.25)