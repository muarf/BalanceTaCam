import math

def simulate_fast_corridors(start, end, offsets=[120.0, 250.0, 400.0, 650.0]):
    d_lat = end[0] - start[0]
    cos_lat = math.cos(math.radians(start[0]))
    d_lon = (end[1] - start[1]) * cos_lat
    norm = math.hypot(d_lat, d_lon)
    if norm < 1e-6:
        return []
    u_lat = d_lat / norm
    u_lon = d_lon / norm
    n_lat = -u_lon
    n_lon = u_lat
    
    candidates = []
    # Test 4 offsets x 2 sides x 2 types = 16 candidates total
    for off in offsets:
        for side in [1.0, -1.0]:
            # Midpoint bypass
            mid_lat = start[0] + (0.5 * norm * u_lat + off * side * n_lat) / 111320.0
            mid_lon = start[1] + (0.5 * norm * u_lon + off * side * n_lon) / (111320.0 * cos_lat)
            candidates.append(([ (mid_lat, mid_lon) ], f"mid_{side}_{int(off)}m"))
            
            # Spanning 2-point bypass
            v1_lat = start[0] + (0.25 * norm * u_lat + off * side * n_lat) / 111320.0
            v1_lon = start[1] + (0.25 * norm * u_lon + off * side * n_lon) / (111320.0 * cos_lat)
            v2_lat = start[0] + (0.75 * norm * u_lat + off * side * n_lat) / 111320.0
            v2_lon = start[1] + (0.75 * norm * u_lon + off * side * n_lon) / (111320.0 * cos_lat)
            candidates.append(([ (v1_lat, v1_lon), (v2_lat, v2_lon) ], f"span_{side}_{int(off)}m"))
            
    return candidates

cands = simulate_fast_corridors((48.868, 2.406), (48.8708, 2.4535))
print(f"Total candidates: {len(cands)}")
for vias, label in cands:
    print(f"  {label}: {vias}")
