import torch
import torch.nn as nn

class DiceLoss(nn.Module):
    def __init__(self, smooth=1e-5):
        super().__init__()
        self.smooth = smooth

    def forward(self, pred, target):
        intersection = (pred * target).sum()
        return 1.0 - ((2.0 * intersection + self.smooth) / (pred.sum() + target.sum() + self.smooth))

class CombinedFocalDiceLoss(nn.Module):
    def __init__(self, alpha=0.8, gamma=2.0):
        super().__init__()
        self.alpha = alpha
        self.gamma = gamma
        self.dice = DiceLoss()

    def forward(self, pred, target):
        bce = -self.alpha * target * torch.log(pred + 1e-7) * ((1 - pred) ** self.gamma) - \
              (1 - self.alpha) * (1 - target) * torch.log(1 - pred + 1e-7) * (pred ** self.gamma)
        return bce.mean() + self.dice(pred, target)

class MultiTaskLoss(nn.Module):
    def __init__(self, weights=(1.0, 1.5, 1.5)):
        super().__init__()
        self.loss_fn = CombinedFocalDiceLoss()
        self.w_ts, self.w_cb, self.w_ff = weights

    def forward(self, preds, targets):
        l_ts = self.loss_fn(preds["thunderstorm"], targets["thunderstorm"])
        l_cb = self.loss_fn(preds["cloudburst"], targets["cloudburst"])
        l_ff = self.loss_fn(preds["flashflood"], targets["flashflood"])
        return self.w_ts * l_ts + self.w_cb * l_cb + self.w_ff * l_ff