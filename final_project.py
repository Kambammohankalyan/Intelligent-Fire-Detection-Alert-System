import cv2
import time
import requests
from ultralytics import YOLO
import pygame

# Base class for alert systems
class AlertSystem:
    def send_alert(self, message):
        raise NotImplementedError("Subclasses must implement send_alert method")

# Derived class for sound alert
class SoundAlert(AlertSystem):
    def __init__(self, sound_file):
        pygame.mixer.init()
        self.sound_file = sound_file
        self.sound_playing = False  # Track if the sound is currently playing

    def send_alert(self, message=None):
        if not self.sound_playing:  # Only play the sound if it's not already playing
            pygame.mixer.music.load(self.sound_file)
            pygame.mixer.music.play(-1)  # Play sound in a continuous loop
            self.sound_playing = True
            print("Playing sound alert!")

    def stop_alert(self):
        if self.sound_playing:  # Stop sound if it was playing
            pygame.mixer.music.stop()
            self.sound_playing = False
            print("Stopping sound alert!")

# Derived class for email alert (only once per fire event)
class EmailAlert(AlertSystem):
    def __init__(self, api_key, domain, recipient_email):
        self.api_key = api_key
        self.domain = domain
        self.recipient_email = recipient_email
        self.email_sent = False  # Flag to indicate whether the email has been sent

    def send_alert(self, message="Fire detected in your area!"):
        if not self.email_sent:
            response = requests.post(
                f"https://api.mailgun.net/v3/{self.domain}/messages",
                auth=("api", self.api_key),
                data={"from": f"FireDetectionSystem <postmaster@{self.domain}>",
                      "to": self.recipient_email,
                      "subject": "Alert! Fire Detected",
                      "text": message})
            if response.status_code == 200:
                print("Email alert sent successfully!")
                self.email_sent = True  # Set the flag once email is sent
            else:
                print(f"Failed to send email alert: {response.status_code}, {response.text}")

    def reset_alert(self):
        self.email_sent = False  # Reset the flag when the fire is no longer detected

# Main FireDetection class using YOLO
class FireDetection:
    def __init__(self, model_path, video_source, alert_systems):
        self.model = YOLO(model_path)
        self.cap = cv2.VideoCapture(video_source)
        self.alert_systems = alert_systems
        self.fire_active = False  # Track fire detection state

    def detect_fire(self):
        while self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                break

            # Run YOLO model on the current frame
            results = self.model(frame)
            detections = results[0].boxes
            fire_detected = any(detection.cls == 0 for detection in detections)

            if fire_detected and not self.fire_active:
                print("Fire detected!")
                self.fire_active = True  # Mark fire as detected
                for alert_system in self.alert_systems:
                    alert_system.send_alert("Fire has been detected!")

                # Visual alert on the frame
                cv2.putText(frame, "FIRE DETECTED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            elif not fire_detected and self.fire_active:
                # Fire is no longer detected, stop alerts
                print("Fire no longer detected.")
                self.fire_active = False
                for alert_system in self.alert_systems:
                    if isinstance(alert_system, EmailAlert):
                        alert_system.reset_alert()
                    elif isinstance(alert_system, SoundAlert):
                        alert_system.stop_alert()

            # Show frame
            cv2.imshow("Fire Detection", results[0].plot())

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.cap.release()
        cv2.destroyAllWindows()
        
# Usage example
if __name__ == "__main__":
    # Initialize sound and email alerts
    # WARNING: Replace these placeholders with your actual credentials before running!
    # Do not commit your actual API keys to GitHub.
    api_key = 'YOUR_MAILGUN_API_KEY'
    domain = 'YOUR_MAILGUN_DOMAIN'
    recipient_email = 'recipient@example.com'
    sound_alert = SoundAlert('firealarm.mp3')
    email_alert = EmailAlert(api_key, domain , recipient_email)

    # Fire detection system with multiple alert types & in place 0 you can use any file if require
    fire_detection = FireDetection('best.pt', 0, [sound_alert, email_alert])

    # Start fire detection
    fire_detection.detect_fire()