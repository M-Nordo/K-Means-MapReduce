import sys

current_idx = None
points = []

for line in sys.stdin:
    idx, coords = line.strip().split('\t')
    point = [float(x) for x in coords.split(',')]
    
    if current_idx == idx:
        points.append(point)
    else:
        if current_idx is not None:
            new_c = [sum(dim)/len(points) for dim in zip(*points)]
            print(",".join(map(str, new_c)))
        current_idx = idx
        points = [point]

if current_idx is not None:
    new_c = [sum(dim)/len(points) for dim in zip(*points)]
    print(",".join(map(str, new_c)))