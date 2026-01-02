"""
Configuration loader for Agentic Deepfake Detection
Loads settings from config.yaml or uses defaults
"""
import yaml
from pathlib import Path
from typing import Dict


def load_config(config_path: str = "config.yaml") -> Dict:
    """
    Load configuration from YAML file
    
    Args:
        config_path: Path to configuration file
        
    Returns:
        Configuration dictionary
    """
    default_config = {
        'consecutive_threshold': 5,
        'confidence_threshold': 0.5,
        'log_directory': './evidence_logs',
        'enable_audio_alert': True,
        'enable_lockdown': False,
        'operator_id': 'OPERATOR_001',
        'device_id': 'DEVICE_001',
        'deployment_type': 'PROTOTYPE',
        'model_path': 'weights/resnetinceptionv1_epoch_32.pth',
        'use_gpu': True,
        'show_threat_overlay': True,
        'enable_statistics': True,
        'warn_threshold_percentage': 60,
        'alert_threshold_percentage': 80,
        'recovery_frames': 10
    }
    
    config_file = Path(config_path)
    
    if config_file.exists():
        try:
            with open(config_file, 'r') as f:
                file_config = yaml.safe_load(f)
                if file_config:
                    default_config.update(file_config)
                    print(f"✅ Configuration loaded from {config_path}")
        except Exception as e:
            print(f"⚠️  Warning: Could not load config file: {e}")
            print("   Using default configuration")
    else:
        print(f"ℹ️  Config file {config_path} not found, using defaults")
    
    return default_config


def save_config(config: Dict, config_path: str = "config.yaml"):
    """
    Save configuration to YAML file
    
    Args:
        config: Configuration dictionary
        config_path: Path to save configuration
    """
    try:
        with open(config_path, 'w') as f:
            yaml.dump(config, f, default_flow_style=False)
        print(f"✅ Configuration saved to {config_path}")
    except Exception as e:
        print(f"❌ Error saving configuration: {e}")


def print_config(config: Dict):
    """Print configuration in a readable format"""
    print("\n" + "=" * 60)
    print("⚙️  SYSTEM CONFIGURATION")
    print("=" * 60)
    for key, value in sorted(config.items()):
        print(f"{key:30s}: {value}")
    print("=" * 60 + "\n")
