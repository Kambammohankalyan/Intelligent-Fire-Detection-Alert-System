# Intelligent Fire Detection and Alert System

An advanced fire safety application that utilizes Deep Learning to detect fire in real-time video streams. The system is designed to provide immediate alerts through local audio alarms and remote email notifications, ensuring rapid response to potential fire hazards.

## Features

- **Real-Time Detection:** Uses the YOLO (You Only Look Once) object detection model (`best.pt`) for fast and accurate fire recognition.
- **Visual Alert:** Draws bounding boxes and "FIRE DETECTED" warning text on the video feed.
- **Audio Alarm:** Plays a loud alarm sound (`firealarm.mp3`) continuously when fire is detected.
- **Email Notification:** Sends an instant alert email via the Mailgun API to specified recipients.
- **Smart Resets:** Automatically stops the alarm and resets the email trigger when the fire is no longer detected.

## Prerequisites

- [Python 3.8+](https://www.python.org/downloads/)
- A [Mailgun](https://www.mailgun.com/) account (for email alerts).
- A webcam or video file source.

## Installation

1. Clone this repository (or download the files):
   ```bash
   git clone <repository-url>
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Before running the system, you need to configure your email credentials in `final_project.py` to enable email alerts.

1. Open `final_project.py` in a text editor.
2. Scroll to the bottom to the `main` block.
3. Replace the placeholder keys with your actual Mailgun details:

   ```python
   api_key = 'YOUR_MAILGUN_API_KEY'
   domain = 'YOUR_MAILGUN_DOMAIN'
   recipient_email = 'recipient@example.com'
   ```

   > **Note:** If you do not want to use email alerts, you can remove `email_alert` from the list when creating the `FireDetection` object.

## Usage

Ensure the model file `best.pt` and sound file `firealarm.mp3` are in the project folder.

Run the application:

```bash
python final_project.py
```

- Press **'q'** to quit the application window.

### Customization

- **Video Source:** By default, it uses the webcam (Index `0`). To use a video file or a different camera, change the second argument in the `FireDetection` call:
  ```python
  fire_detection = FireDetection('best.pt', 'path/to/video.mp4', [sound_alert, email_alert])
  ```

## Project Structure

- `final_project.py`: Core script containing the `FireDetection`, `SoundAlert`, and `EmailAlert` classes.
- `best.pt`: The trained YOLOv8 PyTorch model for fire detection.
- `firealarm.mp3`: The sound file used for the audio alert.
- `requirements.txt`: Python dependencies.
