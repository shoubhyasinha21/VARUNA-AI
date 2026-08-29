import pytest
import torch
import numpy as np
from ingestion.mosdac_fetcher import MOSDACFetcher
from ingestion.imdaa_processor import IMDAAProcessor
from ingestion.dem_topography import DEMTopographyProcessor
from ingestion.grid_aligner import AtmosphericGridAligner
from models.spatiotemporal_unet import MultiTaskNowcastingUNet
from pipeline.inference_engine import NowcastingEngine
from pipeline.alert_dispatcher import AlertDispatcher

def test_ingestion_and_alignment():
    mosdac = MOSDACFetcher()
    imdaa = IMDAAProcessor()
    dem_proc = DEMTopographyProcessor()
    aligner = AtmosphericGridAligner()

    wv, ctt, qpe = mosdac.read_insat_h5(None)
    ctt_drop = aligner.compute_ctt_drop_rate(ctt + 10.0, ctt)
    cape, cin, shear = imdaa.compute_thermodynamic_fields()
    _, slope = dem_proc.extract_topographic_derivatives()

    tensor = aligner.construct_input_tensor(wv, ctt, ctt_drop, qpe, cape, cin, shear, slope)
    assert tensor.shape == (1, 8, 128, 128)
    assert not torch.isnan(tensor).any()

def test_model_forward_pass():
    model = MultiTaskNowcastingUNet(in_channels=8)
    dummy_input = torch.randn(2, 8, 128, 128)
    outputs = model(dummy_input)

    assert "thunderstorm" in outputs
    assert "cloudburst" in outputs
    assert "flashflood" in outputs

    assert outputs["thunderstorm"].shape == (2, 1, 128, 128)
    assert outputs["cloudburst"].shape == (2, 1, 128, 128)
    assert outputs["flashflood"].shape == (2, 1, 128, 128)

def test_xai_and_inference():
    engine = NowcastingEngine()
    dummy_input = torch.randn(1, 8, 128, 128)
    results = engine.predict(dummy_input)

    assert "thunderstorm_map" in results
    assert "xai" in results
    assert "top_driver" in results["xai"]
    assert len(results["xai"]["attributions"]) == 8

def test_alert_thresholds():
    red_alert = AlertDispatcher.evaluate_threat(cb_prob=0.85, ff_prob=0.80, ts_prob=0.50)
    assert "RED" in red_alert["severity"]

    green_alert = AlertDispatcher.evaluate_threat(cb_prob=0.10, ff_prob=0.05, ts_prob=0.20)
    assert "GREEN" in green_alert["severity"]