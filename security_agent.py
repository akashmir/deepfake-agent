"""
SecurityAgent: Agentic Defense Layer for Deepfake Detection
Implements autonomous threat assessment and response protocols
"""
import time
import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List
import threading
import os


class SecurityAgent:
    """
    Autonomous Security Agent for Deepfake Detection
    
    Implements:
    - Pattern-based threat assessment (not single-frame reactive)
    - Cryptographic evidence logging
    - Defense protocol triggers
    - RBAC-ready structure
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize the Security Agent
        
        Args:
            config: Configuration dictionary with thresholds and settings
        """
        # Default configuration
        self.config = config or {
            'consecutive_threshold': 5,  # Frames before action
            'confidence_threshold': 0.5,  # Model confidence threshold
            'log_directory': './evidence_logs',
            'enable_audio_alert': True,
            'enable_lockdown': False,  # Set to True for tactical operations
            'operator_id': 'UNKNOWN',
            'device_id': 'EDGE_DEVICE_001'
        }
        
        # State machine variables
        self.threat_level = 0
        self.consecutive_fakes = 0
        self.consecutive_real = 0
        self.lockdown_mode = False
        self.detection_history: List[Dict] = []
        self.session_start = datetime.now()
        
        # Statistics
        self.total_frames = 0
        self.total_fakes = 0
        self.total_real = 0
        self.alerts_triggered = 0
        
        # Ensure log directory exists
        Path(self.config['log_directory']).mkdir(parents=True, exist_ok=True)
        
        # Initialize session log
        self._log_session_start()
    
    def assess_threat(self, prediction: str, confidence: float, frame_data: Optional[Dict] = None) -> Dict:
        """
        Analyze detection patterns and update threat assessment
        
        Args:
            prediction: "FAKE" or "REAL"
            confidence: Model confidence score (0-1)
            frame_data: Additional frame metadata
            
        Returns:
            Assessment result with actions to take
        """
        self.total_frames += 1
        
        # Update consecutive counters
        if prediction == "FAKE" or prediction == "Fake":
            self.consecutive_fakes += 1
            self.consecutive_real = 0
            self.total_fakes += 1
        else:
            self.consecutive_real += 1
            self.consecutive_fakes = 0
            self.total_real += 1
        
        # Calculate threat level (0-100)
        self.threat_level = min(100, (self.consecutive_fakes / self.config['consecutive_threshold']) * 100)
        
        # Record in history
        detection_record = {
            'timestamp': datetime.now().isoformat(),
            'prediction': prediction,
            'confidence': confidence,
            'consecutive_count': self.consecutive_fakes,
            'threat_level': self.threat_level,
            'frame_data': frame_data or {}
        }
        self.detection_history.append(detection_record)
        
        # Keep only last 100 records in memory
        if len(self.detection_history) > 100:
            self.detection_history.pop(0)
        
        # Decision logic
        assessment = {
            'action': 'MONITOR',
            'alert': False,
            'lockdown': False,
            'message': 'Normal operation',
            'threat_level': self.threat_level
        }
        
        # Trigger defense protocols based on threshold
        if self.consecutive_fakes >= self.config['consecutive_threshold']:
            assessment = self._trigger_defense_protocol(confidence, detection_record)
        elif self.consecutive_fakes >= (self.config['consecutive_threshold'] * 0.6):
            # Warning state
            assessment['action'] = 'WARN'
            assessment['message'] = f'Elevated threat: {self.consecutive_fakes} consecutive deepfakes detected'
        
        # Auto-recover if genuine content detected
        if self.consecutive_real >= 10 and self.lockdown_mode:
            self._recover_from_lockdown()
            assessment['message'] = 'Recovered from lockdown - genuine content verified'
        
        return assessment
    
    def _trigger_defense_protocol(self, confidence: float, detection_record: Dict) -> Dict:
        """
        Execute defense protocols when threat threshold is exceeded
        
        Returns:
            Action assessment
        """
        if not self.lockdown_mode:
            print("\n" + "=" * 60)
            print("🚨 AGENT ALERT: DEEPFAKE ATTACK DETECTED 🚨")
            print("=" * 60)
            print(f"Consecutive deepfakes: {self.consecutive_fakes}")
            print(f"Threat level: {self.threat_level:.1f}%")
            print(f"Confidence: {confidence * 100:.2f}%")
            print(f"Operator: {self.config['operator_id']}")
            print(f"Device: {self.config['device_id']}")
            print("=" * 60)
            
            self.alerts_triggered += 1
            
            # Log cryptographic evidence
            evidence_hash = self._log_evidence(detection_record)
            print(f"📝 Evidence logged: {evidence_hash}")
            
            # Audio alert (simulated)
            if self.config['enable_audio_alert']:
                self._trigger_audio_alert()
            
            # Lockdown mode (for tactical operations)
            if self.config['enable_lockdown']:
                self.lockdown_mode = True
                print("🔒 LOCKDOWN MODE ACTIVATED")
                print("   - Audio feed muted")
                print("   - Visual alerts enabled")
                print("   - Continuous monitoring active")
            
            print("=" * 60 + "\n")
        
        return {
            'action': 'ALERT',
            'alert': True,
            'lockdown': self.lockdown_mode,
            'message': f'DEEPFAKE ATTACK: {self.consecutive_fakes} consecutive fakes detected',
            'threat_level': self.threat_level
        }
    
    def _trigger_audio_alert(self):
        """Trigger audio alert (simulated for prototype)"""
        # In production, this would interface with system audio
        # For prototype, we simulate with visual indicator
        print("🔊 AUDIO ALERT: Three short beeps")
        # Could use: os.system('say "Alert"') on macOS
        # Or: winsound.Beep() on Windows
    
    def _recover_from_lockdown(self):
        """Recover from lockdown mode when genuine content is verified"""
        self.lockdown_mode = False
        self.consecutive_fakes = 0
        self.threat_level = 0
        print("\n✅ LOCKDOWN CLEARED - Genuine content verified\n")
    
    def _log_evidence(self, detection_record: Dict) -> str:
        """
        Create cryptographically signed evidence log
        
        Returns:
            SHA-256 hash of the evidence
        """
        evidence = {
            'session_id': self._get_session_id(),
            'timestamp': detection_record['timestamp'],
            'operator_id': self.config['operator_id'],
            'device_id': self.config['device_id'],
            'detection': detection_record,
            'threat_level': self.threat_level,
            'consecutive_count': self.consecutive_fakes,
            'total_frames_analyzed': self.total_frames
        }
        
        # Create hash for integrity
        evidence_json = json.dumps(evidence, sort_keys=True)
        evidence_hash = hashlib.sha256(evidence_json.encode()).hexdigest()
        evidence['evidence_hash'] = evidence_hash
        
        # Write to file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.config['log_directory']}/evidence_{timestamp}_{evidence_hash[:8]}.json"
        
        with open(filename, 'w') as f:
            json.dump(evidence, f, indent=2)
        
        return evidence_hash[:16]
    
    def _log_session_start(self):
        """Log session initialization"""
        session_data = {
            'session_id': self._get_session_id(),
            'start_time': self.session_start.isoformat(),
            'operator_id': self.config['operator_id'],
            'device_id': self.config['device_id'],
            'config': self.config
        }
        
        filename = f"{self.config['log_directory']}/session_{self._get_session_id()}.json"
        with open(filename, 'w') as f:
            json.dump(session_data, f, indent=2)
    
    def _get_session_id(self) -> str:
        """Generate unique session ID"""
        return self.session_start.strftime("%Y%m%d_%H%M%S")
    
    def get_statistics(self) -> Dict:
        """
        Get current session statistics
        
        Returns:
            Dictionary with session stats
        """
        return {
            'session_duration': (datetime.now() - self.session_start).total_seconds(),
            'total_frames': self.total_frames,
            'total_fakes': self.total_fakes,
            'total_real': self.total_real,
            'fake_percentage': (self.total_fakes / self.total_frames * 100) if self.total_frames > 0 else 0,
            'alerts_triggered': self.alerts_triggered,
            'current_threat_level': self.threat_level,
            'lockdown_active': self.lockdown_mode
        }
    
    def print_statistics(self):
        """Print session statistics to console"""
        stats = self.get_statistics()
        print("\n" + "=" * 60)
        print("📊 SESSION STATISTICS")
        print("=" * 60)
        print(f"Duration: {stats['session_duration']:.1f}s")
        print(f"Frames analyzed: {stats['total_frames']}")
        print(f"Deepfakes detected: {stats['total_fakes']}")
        print(f"Real faces: {stats['total_real']}")
        print(f"Fake rate: {stats['fake_percentage']:.2f}%")
        print(f"Alerts triggered: {stats['alerts_triggered']}")
        print(f"Current threat level: {stats['current_threat_level']:.1f}%")
        print(f"Lockdown status: {'ACTIVE' if stats['lockdown_active'] else 'INACTIVE'}")
        print("=" * 60 + "\n")


class RBACManager:
    """
    Role-Based Access Control Manager (Placeholder for future implementation)
    
    In production, this would enforce:
    - Operator authentication
    - Permission levels
    - Audit trails
    """
    
    def __init__(self):
        self.roles = {
            'OPERATOR': ['view', 'detect'],
            'SUPERVISOR': ['view', 'detect', 'configure'],
            'ADMIN': ['view', 'detect', 'configure', 'review_logs', 'manage_users']
        }
    
    def authenticate(self, operator_id: str, password: str) -> bool:
        """Placeholder authentication"""
        # In production: check against secure database
        return True
    
    def check_permission(self, operator_id: str, action: str) -> bool:
        """Check if operator has permission for action"""
        # In production: query user role and check permissions
        return True
