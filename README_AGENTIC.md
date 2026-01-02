# Agentic Deepfake Detection System 🛡️

An autonomous AI-powered deepfake detection system designed for security agencies, tactical operations, and field deployment. This system goes beyond simple detection by implementing an **intelligent agent** that assesses threats, maintains situational awareness, and executes defense protocols automatically.

## 🎯 Key Features

### Agentic Capabilities
- **Pattern-Based Threat Assessment**: Analyzes consecutive frames instead of reacting to single detections
- **Autonomous Defense Protocols**: Automatically triggers alerts, logging, and lockdown when threats are detected
- **Cryptographic Evidence Logging**: Creates tamper-proof logs with SHA-256 hashing for legal evidence
- **Real-time Threat Level Monitoring**: Continuous assessment with visual threat indicators
- **Self-Recovery**: Automatically exits lockdown when genuine content is verified

### Detection Engine
- **Model**: InceptionResnetV1 (pretrained on VGGFace2)
- **Face Detection**: MTCNN (Multi-task Cascaded Convolutional Networks)
- **Explainability**: GradCAM visualization for detection reasoning
- **Real-time Processing**: Webcam-based live detection

### Operational Features
- **Offline Operation**: No cloud dependency required
- **RBAC Structure**: Role-based access control framework (extensible)
- **Configurable Thresholds**: Adjustable sensitivity for different operational contexts
- **Session Statistics**: Comprehensive analytics and reporting

## 📋 Requirements

```
Python 3.8+
PyTorch >= 1.9.0
CUDA (optional, for GPU acceleration)
```

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/Zhreyu/Realtime-Deepfake-Detection.git deepfake-agent
cd deepfake-agent
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Download the model weights**
You need to download the trained model checkpoint:
- Create a `weights` directory
- Place `resnetinceptionv1_epoch_32.pth` in the `weights` folder
- (For demo purposes, the system will attempt to use pretrained weights if checkpoint is unavailable)

## 💻 Usage

### Basic Mode (Standard Detection)
```bash
python agentic_video_detection.py
```

### Tactical Mode (With Lockdown)
```bash
python agentic_video_detection.py --lockdown --operator AGENT_001 --device BODYCAM_01
```

### Custom Threshold
```bash
python agentic_video_detection.py --threshold 3 --operator FIELD_OPS
```

### Command-Line Arguments
- `--threshold N`: Set consecutive frame threshold for alerts (default: 5)
- `--lockdown`: Enable automatic lockdown mode for tactical operations
- `--operator ID`: Set operator identification
- `--device ID`: Set device identification

### Controls
- **q**: Quit the application
- **s**: Show session statistics in console

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Video Input (Webcam)                  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Face Detection (MTCNN + Haar)               │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│       Deepfake Classification (InceptionResnetV1)        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                   SecurityAgent                          │
│  ┌──────────────────────────────────────────────────┐   │
│  │ 1. Pattern Analysis (Consecutive Frame Tracking) │   │
│  │ 2. Threat Level Calculation                      │   │
│  │ 3. Decision Logic (MONITOR/WARN/ALERT)          │   │
│  │ 4. Defense Protocol Execution                    │   │
│  └──────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
   ┌────────┐  ┌─────────┐  ┌──────────┐
   │ Visual │  │ Crypto  │  │ Lockdown │
   │ Alert  │  │ Logging │  │  Mode    │
   └────────┘  └─────────┘  └──────────┘
```

## 📊 Agent Behavior

The SecurityAgent implements a state machine with the following logic:

1. **MONITOR** (Threat Level: 0-60%)
   - Normal operation
   - Continuous frame analysis
   - No actions triggered

2. **WARN** (Threat Level: 60-80%)
   - Elevated alert state
   - Increased logging frequency
   - Visual warning indicators

3. **ALERT** (Threat Level: 80-100%)
   - Active threat detected
   - Cryptographic evidence logging
   - Audio/visual alerts
   - Optional lockdown activation

4. **RECOVERY**
   - Automatic recovery after 10 consecutive genuine frames
   - Lockdown deactivation
   - Threat level reset

## 📁 Project Structure

```
deepfake-agent/
├── agentic_video_detection.py  # Main agentic detection script
├── security_agent.py            # SecurityAgent and RBAC classes
├── deepfake_detection.py        # Core detection model
├── face_detection.py            # Face detection utilities
├── video_detection.py           # Original detection script
├── requirements.txt             # Python dependencies
├── evidence_logs/               # Auto-generated evidence logs
│   ├── session_*.json          # Session metadata
│   └── evidence_*.json         # Threat evidence with hashes
└── weights/                     # Model checkpoint directory
```

## 🔒 Security Features

### Evidence Logging
Every threat detection creates a cryptographically signed log:
```json
{
  "session_id": "20260102_222156",
  "timestamp": "2026-01-02T22:22:01.123456",
  "operator_id": "AGENT_001",
  "device_id": "BODYCAM_01",
  "detection": {...},
  "threat_level": 95.2,
  "evidence_hash": "a3f2c8b9d1e4..."
}
```

### RBAC (Role-Based Access Control)
Framework supports three roles:
- **OPERATOR**: View and detect
- **SUPERVISOR**: View, detect, and configure
- **ADMIN**: Full access including log review and user management

## 🎯 Use Cases

1. **Field Operations**: Body-cam integration for tactical teams
2. **Social Media Monitoring**: Real-time detection on video streams
3. **Security Checkpoints**: Identity verification at access points
4. **Forensic Analysis**: Evidence collection with cryptographic logging
5. **Training Scenarios**: Educational demonstrations of deepfake threats

## 🚧 Future Enhancements

- [ ] Audio deepfake detection integration
- [ ] TensorFlow Lite conversion for mobile deployment
- [ ] Multi-model ensemble for improved accuracy
- [ ] Cloud synchronization for evidence logs
- [ ] Full MFA implementation
- [ ] Secure firmware update mechanism
- [ ] Compression-aware detection improvements

## 📝 License

This project extends the original [Realtime-Deepfake-Detection](https://github.com/Zhreyu/Realtime-Deepfake-Detection) repository. Please refer to the LICENSE file for details.

## ⚠️ Disclaimer

This system is designed for educational, research, and authorized security operations only. Ensure compliance with local laws and regulations regarding surveillance and biometric data processing.

## 🤝 Contributing

Contributions are welcome! Areas of interest:
- Mobile/edge deployment optimization
- Additional deepfake detection models
- Audio deepfake integration
- Enhanced RBAC implementation
- Multi-language support

## 📧 Contact

For questions, collaboration, or deployment support, please open an issue on the repository.

---

**Built for eRaksha Hackathon 2026** | Strengthening Digital Security Through Autonomous AI
