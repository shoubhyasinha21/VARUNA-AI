import torch
from models.spatiotemporal_unet import MultiTaskNowcastingUNet
from models.explainability import AtmosphericXAI

class NowcastingEngine:
    def __init__(self, weights_path=None, device="cpu"):
        self.device = torch.device(device)
        self.model = MultiTaskNowcastingUNet(in_channels=8).to(self.device)
        if weights_path:
            self.model.load_state_dict(torch.load(weights_path, map_location=self.device))
        self.model.eval()
        self.xai = AtmosphericXAI()

    def predict(self, input_tensor: torch.Tensor):
        input_tensor = input_tensor.to(self.device)
        xai_report = self.xai.compute_saliency(self.model, input_tensor, "cloudburst")
        
        with torch.no_grad():
            preds = self.model(input_tensor)
            
        return {
            "thunderstorm_map": preds["thunderstorm"].squeeze().cpu().numpy(),
            "cloudburst_map": preds["cloudburst"].squeeze().cpu().numpy(),
            "flashflood_map": preds["flashflood"].squeeze().cpu().numpy(),
            "xai": xai_report
        }