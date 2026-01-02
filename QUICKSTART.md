# Quick Start Guide 🚀

## Running the Demo (No Webcam Required)

The easiest way to see the agentic system in action:

```bash
python demo.py
```

This runs automated simulations showing:
- Normal operation with genuine content
- Single isolated deepfake (no alert)
- Sustained attack (triggers alert & lockdown)
- Recovery from lockdown

### Interactive Mode

```bash
python demo.py
# Select option 2
# Then use:
#   r - simulate real face
#   f - simulate fake face
#   s - show statistics
#   q - quit
```

## Running with Real Webcam

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Download Model Weights

You need to obtain the trained model checkpoint. For the prototype:
- The system will attempt to use pretrained weights
- For production, download `resnetinceptionv1_epoch_32.pth` and place in `weights/` folder

### Step 3: Run the Agentic Detector

```bash
# Basic mode
python agentic_video_detection.py

# Tactical mode with lockdown
python agentic_video_detection.py --lockdown --operator FIELD_01 --device BODYCAM_01

# Custom threshold (3 frames instead of 5)
python agentic_video_detection.py --threshold 3
```

### Controls
- **q** - Quit
- **s** - Show statistics in console

## What to Expect

### Demo Mode Output
```
🎬 AGENTIC DEEPFAKE DETECTION - SIMULATION MODE
═══════════════════════════════════════════════

SCENARIO 1: Normal Operation
─────────────────────────────
Frame | Prediction: REAL | Confidence: 0.95 | Threat:   0.0% | Action: MONITOR
...

SCENARIO 3: Deepfake Attack
────────────────────────────
Frame | Prediction: FAKE | Confidence: 0.25 | Threat:  20.0% | Action: MONITOR
Frame | Prediction: FAKE | Confidence: 0.18 | Threat:  40.0% | Action: MONITOR
...
🚨 AGENT ALERT: DEEPFAKE ATTACK DETECTED 🚨
```

### Webcam Mode
- Video window opens showing your webcam
- Faces are detected and analyzed in real-time
- Threat level overlay shows current status
- Alerts trigger when threshold is exceeded

## Evidence Logs

All threat detections are logged to `./evidence_logs/` (or `./demo_logs/` in demo mode):

```json
{
  "session_id": "20260102_222156",
  "timestamp": "2026-01-02T22:22:01.123456",
  "operator_id": "DEMO_OPERATOR",
  "detection": {...},
  "threat_level": 95.2,
  "evidence_hash": "a3f2c8b9..."
}
```

## Troubleshooting

### "Could not open webcam"
- Check if another application is using the webcam
- Try changing camera index in code: `cv2.VideoCapture(1)` instead of `0`

### "Model checkpoint not found"
- The system will use pretrained weights as fallback
- For best results, download the checkpoint file

### CUDA out of memory
- The system will automatically fall back to CPU
- Edit code to set `DEVICE = "cpu"` to force CPU mode

## Next Steps

1. **Test with Deepfake Videos**: Replace `cv2.VideoCapture(0)` with `cv2.VideoCapture("path/to/video.mp4")`
2. **Adjust Thresholds**: Modify `config.yaml` to tune sensitivity
3. **Review Logs**: Check `evidence_logs/` for cryptographic evidence
4. **Add Features**: Extend `SecurityAgent` class for custom behaviors

## Getting Sample Deepfake Videos

For testing:
- **Celeb-DF dataset**: Academic deepfake dataset
- **FaceForensics++**: Research dataset with various deepfake methods
- **DFDC (Deepfake Detection Challenge)**: Large-scale dataset

**Note**: Always use datasets ethically and with proper permissions.
