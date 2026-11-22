import math

def generate_bypass_corridors(start, end, hit_cameras, offsets=[80.0, 150.0, 280.0, 450.0, 700.0]):
    if not hit_cameras:
        return []
    
    # Bounding progress of cameras along start -> end
    d_lat = end[0] - start[0]
    cos_lat = math.cos(math.radians(start[0]))
    d_lon = (end[1] - start[1]) * cos_lat
    norm = math.hypot(d_lat, d_lon)
    if norm == 0:
        return []
    
    u_lat = d_lat / norm
    u_lon = d_lon / norm
    
    # Orthogonal vector (left/right)
    n_lat = -u_lon
    n_lon = u_lat
    
    # Find span of camera obstacles along progress
    projections = []
    for c in hit_cameras:
        c_lat_diff = c[0] - start[0]
        c_lon_diff = (c[1] - start[1]) * cos_lat
        proj = c_lat_diff * u_lat + c_lon_diff * u_lon
        projections.append(proj)
    
    min_p = max(50.0, min(projections) - 40.0)
    max_p = min(norm - 50.0, max(projections) + 40.0)
    
    corridors = []
    # Test multiple fractions along the obstacle zone (e.g. 1/3, 1/2, 2/3)
    for off in offsets:
        for side in [1.0, -1.0]:
            # Midpoint bypass (single via)
            mid_p = (min_p + max_p) / 2.0
            mid_base_lat = start[0] + (mid_p * u_lat) / 111320.0
            mid_base_lon = start[1] + (mid_p * u_lon) / (111320.0 * cos_lat)
            via_lat = mid_base_lat + (off * side * n_lat) / 111320.0
            via_lon = mid_base_lon + (off * side * n_lon) / (111320.0 * cos_lat)
            
            # Double via bypass (spanning the entire camera cluster)
            p1 = min_p + (max_p - min_p) * 0.3
            p2 = min_p + (max_p - min_p) * 0.7
            
            v1_lat = start[0] + (p1 * u_lat + off * side * n_lat) / 111320.0
            v1_lon = start[1] + (p1 * u_lon + off * side * n_lon) / (111320.0 * cos_lat)
            
            v2_lat = start[0] + (p2 * u_lat + off * side * n_lat) / 111320.0
            v2_lon = start[1] + (p2 * u_lon + off * side * n_lon) / (111320.0 * cos_lat)
            
            corridors.append(([ (via_lat, via_lon) ], f"mid_{side}_{int(off)}m"))
            corridors.append(([ (v1_lat, v1_lon), (v2_lat, v2_lon) ], f"span_{side}_{int(off)}m"))
            
    return corridors

start = (48.868, 2.406)
end = (48.856, 2.457)
cams = [ (48.865 - i*0.001, 2.410 + i*0.004) for i in range(10) ]

corridors = generate_bypass_corridors(start, end, cams)
print(f"Generated {len(corridors)} bypass corridors spanning the camera cluster.")
for vias, label in corridors[:6]:
    print(f"  {label}: {len(vias)} vias -> {vias[0]}")
