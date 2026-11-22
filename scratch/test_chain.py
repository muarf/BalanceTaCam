import math

def progress_factor(p, start, end):
    d_lat = end[0] - start[0]
    cos_lat = math.cos(math.radians(start[0]))
    d_lon = (end[1] - start[1]) * cos_lat
    norm_sq = d_lat*d_lat + d_lon*d_lon
    if norm_sq <= 1e-12:
        return 0.0
    v_lat = p[0] - start[0]
    v_lon = (p[1] - start[1]) * cos_lat
    return (v_lat * d_lat + v_lon * d_lon) / norm_sq

start = (48.868, 2.406)
end = (48.870, 2.453)

vias = [(48.869, 2.430)] # middle corridor
v_start = (48.867, 2.410) # early detour near departure
v_end = (48.871, 2.450) # late detour near arrival

all_vias = [vias[0], v_end, v_start]
sorted_vias = sorted(all_vias, key=lambda p: progress_factor(p, start, end))

for p in sorted_vias:
    print(f"Via: {p} -> t={progress_factor(p, start, end):.3f}")
