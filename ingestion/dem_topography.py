import numpy as np
from scipy.ndimage import sobel

class DEMTopographyProcessor:
    """
    Processes high-resolution DEM data to generate slope gradients
    and hydrological flow concentration factors for flash flood routing.
    """
    def __init__(self, target_shape=(128, 128)):
        self.shape = target_shape

    def extract_topographic_derivatives(self, dem_array: np.ndarray = None):
        if dem_array is None:
            # Synthetic elevation model: steep valley gradient (500m to 3500m)
            x = np.linspace(0, 1, self.shape[1])
            y = np.linspace(0, 1, self.shape[0])
            xx, yy = np.meshgrid(x, y)
            dem_array = 500.0 + 3000.0 * np.sin(xx * np.pi) * np.cos(yy * np.pi)

        dx = sobel(dem_array, axis=1)
        dy = sobel(dem_array, axis=0)
        slope = np.hypot(dx, dy)
        norm_slope = (slope - np.mean(slope)) / (np.std(slope) + 1e-6)
        return dem_array, norm_slope