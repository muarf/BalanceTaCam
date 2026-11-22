import re

line = '  - { id: africa-algeria, name: "Algeria", country: "AF", geopath: "africa/algeria" }'
pattern = r'id:\s*(\S+),\s*name:\s*"([^"]*)",\s*country:\s*"(\w+)",\s*geopath:\s*"([^"]+)"'

m = re.search(pattern, line)
print("Result with original regex:", m)

fixed_pattern = r'id:\s*([a-zA-Z0-9_-]+),\s*name:\s*"([^"]*)",\s*country:\s*"(\w+)",\s*geopath:\s*"([^"]+)"'
m2 = re.search(fixed_pattern, line)
print("Result with fixed regex:", m2.groups() if m2 else "FAILED")

# Test on all lines of offline_regions.yml
with open("app/src/main/assets/offline_regions.yml") as f:
    lines = f.readlines()
orig_count = sum(1 for l in lines if re.search(pattern, l))
fixed_count = sum(1 for l in lines if re.search(fixed_pattern, l))
print(f"Total lines: {len(lines)}, matched with orig: {orig_count}, matched with fixed: {fixed_count}")
