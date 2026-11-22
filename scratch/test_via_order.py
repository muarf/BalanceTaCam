import math

def project_factor(p_lat, p_lon, start_lat, start_lon, end_lat, end_lon):
    # Scalar projection along start -> end vector
    d_lat = end_lat - start_lat
    d_lon = (end_lon - start_lon) * math.cos(math.radians(start_lat))
    norm_sq = d_lat*d_lat + d_lon*d_lon
    if norm_sq == 0:
        return 0.0
    v_lat = p_lat - start_lat
    v_lon = (p_lon - start_lon) * math.cos(math.radians(start_lat))
    return (v_lat * d_lat + v_lon * d_lon) / norm_sq

# Example: start = Gambetta (48.865, 2.400), end = Montreuil (48.870, 2.450)
start = (48.865, 2.400)
end = (48.870, 2.450)

# Camera 1 at Ferber (48.866, 2.406) -> t1
# Camera 2 at Bagnolet (48.868, 2.420) -> t2
t1 = project_factor(48.866, 2.406, start[0], start[1], end[0], end[1])
t2 = project_factor(48.868, 2.420, start[0], start[1], end[0], end[1])
print(f"t1 (Ferber): {t1:.3f}, t2 (Bagnolet): {t2:.3f}")
