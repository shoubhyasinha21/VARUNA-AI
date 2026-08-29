import numpy as np
import torch

class AtmosphericGridAligner:
    """Fuses multi-modal observations into a standardized PyTorch tensor of shape (1, 8, H, W)."""
    def __init__(self, grid_shape=(128, 128)):
        self.grid_shape = grid_shape

    def compute_ctt_drop_rate(self, ctt_t0: np.ndarray, ctt_t1: np.ndarray, dt_hours: float = 0.5) -> np.ndarray:
        """Calculates rapid cloud cooling rate (K/hr). Values < -20 K/hr validate updrafts."""
        return (ctt_t1 - ctt_t0) / dt_hours

    def construct_input_tensor(self, iwv: np.ndarray, ctt: np.ndarray, ctt_drop: np.ndarray, 
                               qpe: np.ndarray, cape: np.ndarray, cin: np.ndarray, 
                               shear: np.ndarray, slope: np.ndarray) -> torch.Tensor:
        feature_stack = np.stack([
            iwv, ctt, ctt_drop, qpe,
            cape, cin, shear, slope
        ], axis=0).astype(np.float32)

        # Apply Z-score standardization across each channel
        for c in range(feature_stack.shape[0]):
            mean, std = np.mean(feature_stack[c]), np.std(feature_stack[c])
            feature_stack[c] = (feature_stack[c] - mean) / (std + 1e-6)

        return torch.tensor(feature_stack).unsqueeze(0)