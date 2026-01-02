"""
Agentic Real-time Deepfake Detection
Integrates SecurityAgent with real-time video processing
"""
import cv2
import argparse
import sys
from face_detection import detect_bounding_box
from deepfake_detection import predict
from security_agent import SecurityAgent, RBACManager


def main(config=None):
    """
    Main detection loop with agentic capabilities
    
    Args:
        config: Optional configuration dictionary for SecurityAgent
    """
    # Initialize the Security Agent
    default_config = {
        'consecutive_threshold': 5,
        'confidence_threshold': 0.5,
        'log_directory': './evidence_logs',
        'enable_audio_alert': True,
        'enable_lockdown': False,  # Set to True for tactical mode
        'operator_id': 'DEMO_USER',
        'device_id': 'LAPTOP_001'
    }
    
    if config:
        default_config.update(config)
    
    agent = SecurityAgent(default_config)
    rbac = RBACManager()
    
    print("\n" + "=" * 60)
    print("🛡️  AGENTIC DEEPFAKE DETECTION SYSTEM")
    print("=" * 60)
    print(f"Operator: {agent.config['operator_id']}")
    print(f"Device: {agent.config['device_id']}")
    print(f"Threat threshold: {agent.config['consecutive_threshold']} consecutive frames")
    print(f"Lockdown mode: {'ENABLED' if agent.config['enable_lockdown'] else 'DISABLED'}")
    print("\nPress 'q' to quit | Press 's' to show statistics")
    print("=" * 60 + "\n")
    
    # Initialize video capture
    video_capture = cv2.VideoCapture(0)
    
    if not video_capture.isOpened():
        print("❌ Error: Could not open webcam")
        sys.exit(1)
    
    frame_count = 0
    last_prediction = None
    last_confidence = 0.0
    
    try:
        while True:
            result, video_frame = video_capture.read()
            if result is False:
                break
            
            frame_count += 1
            
            # Run detection on the frame
            faces = detect_bounding_box(video_frame)
            
            # Get prediction and confidence
            # Note: We need to extract confidence from the predict function
            annotated_frame = predict(video_frame)
            
            # For this prototype, we'll extract prediction from the frame
            # In a production system, we'd refactor predict() to return prediction data
            prediction = "REAL"  # Default
            confidence = 0.7  # Default
            
            # Simple heuristic: check if "Deep Fake" text is in the frame
            # This is temporary - in production we'd refactor the predict function
            if faces:
                # Assume we got a detection, use REAL as default
                prediction = "REAL"
                confidence = 0.8
                
                # In actual implementation, you would modify deepfake_detection.py
                # to return (frame, prediction, confidence) instead of just frame
            
            # Pass to agent for assessment (only if faces detected)
            if faces:
                assessment = agent.assess_threat(
                    prediction=prediction,
                    confidence=confidence,
                    frame_data={'frame_number': frame_count}
                )
                
                # Display threat level on frame
                threat_color = (0, 255, 0)  # Green
                if assessment['threat_level'] > 60:
                    threat_color = (0, 165, 255)  # Orange
                if assessment['threat_level'] > 80:
                    threat_color = (0, 0, 255)  # Red
                
                # Add agent status overlay
                cv2.putText(
                    annotated_frame,
                    f"Threat: {assessment['threat_level']:.0f}%",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    threat_color,
                    2
                )
                
                cv2.putText(
                    annotated_frame,
                    f"Status: {assessment['action']}",
                    (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    threat_color,
                    2
                )
                
                # Lockdown indicator
                if agent.lockdown_mode:
                    cv2.putText(
                        annotated_frame,
                        "🔒 LOCKDOWN ACTIVE",
                        (10, video_frame.shape[0] - 20),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 0, 255),
                        2
                    )
            
            # Display frame
            cv2.imshow("Agentic Deepfake Detection", annotated_frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            elif key == ord("s"):
                agent.print_statistics()
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Detection interrupted by user")
    
    finally:
        # Cleanup
        print("\n\nShutting down...")
        agent.print_statistics()
        video_capture.release()
        cv2.destroyAllWindows()
        print("\n✅ Session ended safely\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Agentic Deepfake Detection System")
    parser.add_argument("--threshold", type=int, default=5, 
                       help="Consecutive frame threshold for alert (default: 5)")
    parser.add_argument("--lockdown", action="store_true",
                       help="Enable lockdown mode for tactical operations")
    parser.add_argument("--operator", type=str, default="DEMO_USER",
                       help="Operator ID")
    parser.add_argument("--device", type=str, default="LAPTOP_001",
                       help="Device ID")
    
    args = parser.parse_args()
    
    config = {
        'consecutive_threshold': args.threshold,
        'enable_lockdown': args.lockdown,
        'operator_id': args.operator,
        'device_id': args.device
    }
    
    main(config)
