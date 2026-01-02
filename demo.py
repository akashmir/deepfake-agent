"""
Quick Start Demo for Agentic Deepfake Detection
This script simulates deepfake detection without requiring webcam or model weights
Perfect for testing the agentic logic without full setup
"""
import time
import random
from security_agent import SecurityAgent


def simulate_detection_stream():
    """
    Simulate a video stream with both real and fake detections
    Demonstrates the agent's behavior in different scenarios
    """
    print("\n" + "=" * 70)
    print("🎬 AGENTIC DEEPFAKE DETECTION - SIMULATION MODE")
    print("=" * 70)
    print("\nThis demo simulates a video stream to demonstrate agent behavior")
    print("without requiring a webcam or model weights.\n")
    
    # Initialize agent with demo config
    config = {
        'consecutive_threshold': 5,
        'confidence_threshold': 0.5,
        'log_directory': './demo_logs',
        'enable_audio_alert': True,
        'enable_lockdown': True,
        'operator_id': 'DEMO_OPERATOR',
        'device_id': 'SIMULATOR_001'
    }
    
    agent = SecurityAgent(config)
    
    # Simulation scenarios
    scenarios = {
        'normal': [
            ('REAL', 0.95), ('REAL', 0.92), ('REAL', 0.88),
            ('REAL', 0.91), ('REAL', 0.93)
        ],
        'single_fake': [
            ('REAL', 0.89), ('FAKE', 0.35), ('REAL', 0.92),
            ('REAL', 0.90), ('REAL', 0.88)
        ],
        'attack': [
            ('FAKE', 0.25), ('FAKE', 0.18), ('FAKE', 0.22),
            ('FAKE', 0.31), ('FAKE', 0.28), ('FAKE', 0.19)
        ],
        'recovery': [
            ('REAL', 0.87), ('REAL', 0.91), ('REAL', 0.89),
            ('REAL', 0.93), ('REAL', 0.90), ('REAL', 0.88),
            ('REAL', 0.92), ('REAL', 0.94), ('REAL', 0.91),
            ('REAL', 0.89), ('REAL', 0.93), ('REAL', 0.90)
        ]
    }
    
    print("\n📊 Running simulation scenarios...\n")
    
    # Scenario 1: Normal operation
    print("─" * 70)
    print("SCENARIO 1: Normal Operation (All Genuine Content)")
    print("─" * 70)
    for prediction, confidence in scenarios['normal']:
        assessment = agent.assess_threat(prediction, confidence, {'scenario': 'normal'})
        print(f"Frame | Prediction: {prediction:4s} | Confidence: {confidence:.2f} | "
              f"Threat: {assessment['threat_level']:5.1f}% | Action: {assessment['action']}")
        time.sleep(0.3)
    
    print("\n")
    time.sleep(1)
    
    # Scenario 2: Single isolated fake
    print("─" * 70)
    print("SCENARIO 2: Isolated Fake Frame (No Alert Expected)")
    print("─" * 70)
    for prediction, confidence in scenarios['single_fake']:
        assessment = agent.assess_threat(prediction, confidence, {'scenario': 'single_fake'})
        print(f"Frame | Prediction: {prediction:4s} | Confidence: {confidence:.2f} | "
              f"Threat: {assessment['threat_level']:5.1f}% | Action: {assessment['action']}")
        time.sleep(0.3)
    
    print("\n")
    time.sleep(1)
    
    # Scenario 3: Deepfake attack
    print("─" * 70)
    print("SCENARIO 3: Deepfake Attack (Alert Should Trigger)")
    print("─" * 70)
    for prediction, confidence in scenarios['attack']:
        assessment = agent.assess_threat(prediction, confidence, {'scenario': 'attack'})
        print(f"Frame | Prediction: {prediction:4s} | Confidence: {confidence:.2f} | "
              f"Threat: {assessment['threat_level']:5.1f}% | Action: {assessment['action']}")
        time.sleep(0.3)
    
    print("\n")
    time.sleep(2)
    
    # Scenario 4: Recovery from attack
    print("─" * 70)
    print("SCENARIO 4: Recovery (Lockdown Should Clear)")
    print("─" * 70)
    for prediction, confidence in scenarios['recovery']:
        assessment = agent.assess_threat(prediction, confidence, {'scenario': 'recovery'})
        print(f"Frame | Prediction: {prediction:4s} | Confidence: {confidence:.2f} | "
              f"Threat: {assessment['threat_level']:5.1f}% | Action: {assessment['action']}")
        time.sleep(0.3)
    
    print("\n")
    time.sleep(1)
    
    # Show final statistics
    print("\n")
    agent.print_statistics()
    
    # Show sample evidence log
    print("=" * 70)
    print("📁 Evidence Logs Created:")
    print("=" * 70)
    import os
    if os.path.exists(config['log_directory']):
        logs = os.listdir(config['log_directory'])
        for log in logs[:5]:  # Show first 5
            print(f"  • {log}")
        if len(logs) > 5:
            print(f"  ... and {len(logs) - 5} more files")
    print("\n")


def interactive_demo():
    """
    Interactive mode where user can manually trigger detections
    """
    print("\n" + "=" * 70)
    print("🎮 INTERACTIVE DEMO MODE")
    print("=" * 70)
    print("\nCommands:")
    print("  r - Simulate REAL face detection")
    print("  f - Simulate FAKE face detection")
    print("  s - Show statistics")
    print("  q - Quit")
    print("\n")
    
    config = {
        'consecutive_threshold': 3,
        'log_directory': './interactive_logs',
        'enable_lockdown': True,
        'operator_id': 'INTERACTIVE_USER',
        'device_id': 'MANUAL_TESTER'
    }
    
    agent = SecurityAgent(config)
    frame_count = 0
    
    while True:
        cmd = input("Enter command (r/f/s/q): ").strip().lower()
        
        if cmd == 'q':
            break
        elif cmd == 's':
            agent.print_statistics()
        elif cmd in ['r', 'f']:
            frame_count += 1
            prediction = "REAL" if cmd == 'r' else "FAKE"
            confidence = random.uniform(0.7, 0.95) if cmd == 'r' else random.uniform(0.1, 0.4)
            
            assessment = agent.assess_threat(
                prediction,
                confidence,
                {'frame_number': frame_count, 'mode': 'interactive'}
            )
            
            print(f"\n  Prediction: {prediction}")
            print(f"  Confidence: {confidence:.2%}")
            print(f"  Threat Level: {assessment['threat_level']:.1f}%")
            print(f"  Action: {assessment['action']}")
            if assessment.get('alert'):
                print("  ⚠️  ALERT TRIGGERED!")
            if agent.lockdown_mode:
                print("  🔒 LOCKDOWN ACTIVE")
            print()
        else:
            print("  Invalid command. Use r/f/s/q\n")
    
    print("\nFinal statistics:")
    agent.print_statistics()


if __name__ == "__main__":
    print("\nSelect demo mode:")
    print("1. Automated Simulation (Default)")
    print("2. Interactive Mode")
    
    choice = input("\nEnter choice (1 or 2, press Enter for default): ").strip()
    
    if choice == '2':
        interactive_demo()
    else:
        simulate_detection_stream()
    
    print("\n✨ Demo complete! Check the log directories for evidence files.\n")
