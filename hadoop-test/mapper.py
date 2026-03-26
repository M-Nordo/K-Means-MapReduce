import sys
import math

def get_centroids():
    centroids = []
    with open('centroids.txt', 'r') as f:
        for line in f:
            centroids.append([float(x) for x in line.strip().split(',')])
    return centroids

centroids = get_centroids()

for line in sys.stdin:
    line = line.strip()
    if not line: continue
    point = [float(x) for x in line.split(',')]
    
    min_dist = float('inf')
    closest_idx = 0
    
    for i, c in enumerate(centroids):
        dist = math.sqrt(sum((p - q)**2 for p, q in zip(point, c)))
        if dist < min_dist:
            min_dist = dist
            closest_idx = i
            
    print("{0}\t{1}".format(closest_idx, line))