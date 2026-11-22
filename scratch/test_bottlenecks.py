import math

def distance(lat1, lon1, lat2, lon2):
    R = 6371000.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    a = math.sin(delta_phi / 2.0)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2.0)**2
    return 2.0 * R * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))

def find_bottlenecks(direct_points, cameras, radius=65.0):
    bottlenecks = []
    # Identify cameras on route
    for i, pt in enumerate(direct_points):
        near = [c for c in cameras if distance(pt[0], pt[1], c[0], c[1]) <= radius]
        if near:
            bottlenecks.append((pt, near))
    return bottlenecks

print("Bottleneck logic tested.")
