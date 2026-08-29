import os
import torch
from torch.utils.data import Dataset, DataLoader
import numpy as np
from models.spatiotemporal_unet import MultiTaskNowcastingUNet
from models.loss_functions import MultiTaskLoss

class SyntheticConvectiveDataset(Dataset):
    """
    Generates synthetic multi-channel atmospheric grids (8 channels)
    and binary ground-truth hazard masks for Thunderstorms, Cloudbursts, and Flash Floods.
    """
    def __init__(self, num_samples=200, grid_size=(128, 128)):
        self.num_samples = num_samples
        self.grid_size = grid_size

    def __len__(self):
        return self.num_samples

    def __getitem__(self, idx):
        H, W = self.grid_size
        # 8 Input Channels: [IWV, CTT, CTT_Drop, QPE, CAPE, CIN, Shear, Slope]
        x = np.random.randn(8, H, W).astype(np.float32)

        # Generate localized high-risk convective centers
        ts_target = np.zeros((1, H, W), dtype=np.float32)
        cb_target = np.zeros((1, H, W), dtype=np.float32)
        ff_target = np.zeros((1, H, W), dtype=np.float32)

        cx, cy = np.random.randint(20, H - 20), np.random.randint(20, W - 20)
        yy, xx = np.ogrid[:H, :W]
        dist = np.sqrt((yy - cx)**2 + (xx - cy)**2)

        # Inject extreme signatures at storm center
        x[0, dist < 15] += 2.5   # High IWV accumulation
        x[1, dist < 15] -= 3.0   # Cold cloud top
        x[2, dist < 15] -= 2.0   # Rapid CTT drop
        x[4, dist < 15] += 2.8   # High CAPE

        ts_target[0, dist < 20] = 1.0
        cb_target[0, dist < 10] = 1.0
        ff_target[0, (dist < 12) & (x[7] > 0.5)] = 1.0

        return torch.from_numpy(x), {
            "thunderstorm": torch.from_numpy(ts_target),
            "cloudburst": torch.from_numpy(cb_target),
            "flashflood": torch.from_numpy(ff_target)
        }

def train_nowcasting_model(epochs=5, batch_size=4, lr=1e-3, save_path="models/weights.pth"):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[Training] Initializing on compute device: {device}")

    dataset = SyntheticConvectiveDataset(num_samples=100)
    loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

    model = MultiTaskNowcastingUNet(in_channels=8).to(device)
    criterion = MultiTaskLoss(weights=(1.0, 1.5, 1.5))
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)

    model.train()
    for epoch in range(epochs):
        epoch_loss = 0.0
        for batch_x, batch_y in loader:
            batch_x = batch_x.to(device)
            batch_y = {k: v.to(device) for k, v in batch_y.items()}

            optimizer.zero_grad()
            preds = model(batch_x)
            loss = criterion(preds, batch_y)
            loss.backward()
            optimizer.step()

            epoch_loss += loss.item()

        avg_loss = epoch_loss / len(loader)
        print(f"Epoch [{epoch+1}/{epochs}] - Total Multi-Task Loss: {avg_loss:.4f}")

    torch.save(model.state_dict(), save_path)
    print(f"[Training] Model weights saved successfully to {save_path}")

if __name__ == "__main__":
    train_nowcasting_model()