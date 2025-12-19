#!/usr/bin/env python3
"""
webcam_face_detector.py
Small OpenCV project:
- Uses your webcam to detect faces and eyes (Haar cascades).
- Shows FPS, lets you toggle grayscale mode, and save snapshots.
- Controls:
    q  - quit
    g  - toggle grayscale / color
    s  - save snapshot (saved to ./snapshots)
    h  - toggle help overlay
"""

import cv2
import time
import os
from pathlib import Path
import argparse

# Use OpenCV's bundled Haar cascades
FACE_CASCADE = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
EYE_CASCADE  = cv2.data.haarcascades + "haarcascade_eye.xml"

def ensure_snapshots_dir():
    p = Path("snapshots")
    p.mkdir(exist_ok=True)
    return p

def draw_overlay(frame, fps, grayscale, help_on):
    h, w = frame.shape[:2]
    overlay_text = f"FPS: {fps:.1f} | Mode: {'GRAY' if grayscale else 'COLOR'}"
    cv2.putText(frame, overlay_text, (10, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

    if help_on:
        help_lines = [
            "'q' - quit",
            "'g' - toggle grayscale",
            "'s' - save snapshot",
            "'h' - toggle this help"
        ]
        y0 = 40
        for i, line in enumerate(help_lines):
            cv2.putText(frame, line, (10, 40 + i*20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200,200,200), 1)

def detect_and_draw(frame, face_cascade, eye_cascade, grayscale):
    # If working in grayscale detection is more accurate/fast
    if grayscale:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    else:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60,60))

    for (x,y,w,h) in faces:
        # Draw face rectangle
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0), 2)
        cv2.putText(frame, "Face", (x, y-6), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,0,0), 2)

        # Region of interest for eyes (inside face)
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=8, minSize=(15,15))
        for (ex,ey,ew,eh) in eyes:
            cv2.rectangle(roi_color, (ex,ey), (ex+ew, ey+eh), (0,255,0), 2)

def main(camera_index=0, width=640, height=480):
    snapshots_dir = ensure_snapshots_dir()

    face_cascade = cv2.CascadeClassifier(FACE_CASCADE)
    eye_cascade  = cv2.CascadeClassifier(EYE_CASCADE)

    cap = cv2.VideoCapture(camera_index)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    if not cap.isOpened():
        print("ERROR: Cannot open camera. Try a different camera index or check permissions.")
        return

    grayscale = False
    help_on = True

    prev_time = time.time()
    fps = 0.0
    frame_count = 0
    t0 = time.time()

    print("Starting webcam. Press 'h' for help. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("ERROR: Failed to grab frame.")
            break

        frame_count += 1
        # Compute FPS every 15 frames to smooth spikes
        if frame_count % 15 == 0:
            now = time.time()
            fps = 15.0 / (now - prev_time)
            prev_time = now

        # Make a copy to draw on (so we can toggle grayscale display)
        display_frame = frame.copy()

        # Perform detection (works on grayscale internally but we draw on display_frame)
        detect_and_draw(display_frame, face_cascade, eye_cascade, grayscale=True)

        # If user wants grayscale display, convert for visualization
        if grayscale:
            display_frame = cv2.cvtColor(display_frame, cv2.COLOR_BGR2GRAY)
            display_frame = cv2.cvtColor(display_frame, cv2.COLOR_GRAY2BGR)  # convert back so overlay draws the same

        draw_overlay(display_frame, fps, grayscale, help_on)

        cv2.imshow("Webcam Face & Eye Detector", display_frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('g'):
            grayscale = not grayscale
        elif key == ord('s'):
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            filename = snapshots_dir / f"snapshot_{timestamp}.png"
            cv2.imwrite(str(filename), frame)  # save original color frame
            print(f"Saved snapshot: {filename}")
        elif key == ord('h'):
            help_on = not help_on

    cap.release()
    cv2.destroyAllWindows()
    total_time = time.time() - t0
    avg_fps = frame_count / total_time if total_time > 0 else 0.0
    print(f"Exited. Processed {frame_count} frames in {total_time:.2f}s (avg {avg_fps:.2f} FPS).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple webcam face+eye detector using OpenCV.")
    parser.add_argument("--cam", type=int, default=0, help="webcam index (default 0)")
    parser.add_argument("--width", type=int, default=640, help="frame width")
    parser.add_argument("--height", type=int, default=480, help="frame height")
    args = parser.parse_args()
    main(camera_index=args.cam, width=args.width, height=args.height)
