import torch
import numpy as np

class AtmosphericXAI:
    def __init__(self, channel_names=None):
        self.channel_names = channel_names or [
            "Integrated Water Vapor (IWV)", "Cloud Top Temp (CTT)", "CTT Drop Rate",
            "Satellite QPE", "CAPE", "CIN", "Wind Shear", "Topographic Slope"
        ]

    def compute_saliency(self, model, input_tensor, target_task="cloudburst"):
        input_tensor.requires_grad = True
        preds = model(input_tensor)
        target = preds[target_task].sum()
        target.backward()

        saliency = input_tensor.grad.data.abs().squeeze(0).cpu().numpy()
        mean_weights = np.mean(saliency, axis=(1, 2))
        top_idx = int(np.argmax(mean_weights))

        return {
            "top_driver": self.channel_names[top_idx],
            "attributions": {self.channel_names[i]: float(mean_weights[i]) for i in range(len(self.channel_names))}
        }