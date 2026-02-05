def normalize(v, vmin, vmax):
    return max(0, min(1, (v - vmin) / (vmax - vmin)))
