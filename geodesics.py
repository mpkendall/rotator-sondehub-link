import math

R = 6371e3  # earth radius in meters

def calculate_azimuth_elevation(lat1, lon1, lat2, lon2, alt1, alt2):
    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    # Observer position (on surface)
    r1 = R + alt1
    x1 = r1 * math.cos(lat1) * math.cos(lon1)
    y1 = r1 * math.cos(lat1) * math.sin(lon1)
    z1 = r1 * math.sin(lat1)

    # Target position (with altitude)
    r2 = R + alt2
    x2 = r2 * math.cos(lat2) * math.cos(lon2)
    y2 = r2 * math.cos(lat2) * math.sin(lon2)
    z2 = r2 * math.sin(lat2)

    # Line of sight vector
    dx = x2 - x1
    dy = y2 - y1
    dz = z2 - z1

    # Local ENU frame
    east  = [-math.sin(lon1), math.cos(lon1), 0]
    north = [-math.sin(lat1)*math.cos(lon1),
             -math.sin(lat1)*math.sin(lon1),
              math.cos(lat1)]
    up    = [math.cos(lat1)*math.cos(lon1),
             math.cos(lat1)*math.sin(lon1),
             math.sin(lat1)]

    # Projections
    e = dx*east[0] + dy*east[1] + dz*east[2]
    n = dx*north[0] + dy*north[1] + dz*north[2]
    u = dx*up[0] + dy*up[1] + dz*up[2]

    horizontal = math.hypot(e, n)
    if horizontal < 1e-9:
        # Target is essentially directly above or below the observer.
        az = 0.0
        el = 90.0 if u > 0 else -90.0
    else:
        az = math.degrees(math.atan2(e, n)) % 360
        el = math.degrees(math.atan2(u, horizontal))

    return az, el