# Video Processing Tool

A Python-based video processing utility designed for working with local video files and RTSP streams.

The application provides a simple command-line interface for:

- RTSP video recording
- Frame-based video cutting
- Motion detection

The project also supports **RTSP simulation without a physical camera** by using FFmpeg to stream a local video through a MediaMTX RTSP server.

---

## Features

### 1. RTSP Video Recorder

Connects to an RTSP stream and records the incoming video to an MP4 file.

The recorder:
- Accepts an RTSP URL
- Connects to the RTSP stream using OpenCV
- Reads frames continuously
- Detects stream FPS
- Detects video resolution
- Saves the received stream as an MP4 file
- Allows the user to stop recording interactively

**Example:**
```
Input:  rtsp://<camera-ip>/stream
Output: recorded_video.mp4
```

### 2. Video Frame Cutter

Extracts a specific portion of a video based on frame numbers.

The user provides:
- Video file path
- Starting frame number
- Ending frame number

The tool reads the video frame by frame and creates a new MP4 file containing only the requested frame range.

**Example:**
```
Input:  Video: video.mp4, Start Frame: 1500, End Frame: 3000
Output: clip_1500_3000.mp4
```

The source video's FPS is preserved when generating the extracted clip.

### 3. Motion Detection

Detects motion in a video source frame by frame.

The tool supports:
- Local video files
- RTSP streams

Motion detection can be performed using frame-based motion analysis/background subtraction. When motion is detected, the corresponding frame number is reported.

**Example:**
```
Processing video...
Motion detected at frame: 245
Motion detected at frame: 246
Motion detected at frame: 247
Motion detected at frame: 310
Motion detected at frame: 311
```

---

## RTSP Simulation Without a Physical Camera

A physical IP camera is not required to test the RTSP functionality.

A local MP4 video can be used as a simulated camera source by combining:
- FFmpeg
- MediaMTX
- OpenCV

The local video is continuously streamed through FFmpeg and published to a MediaMTX RTSP server. The application then connects to that RTSP stream just as it would connect to a real camera.

### RTSP Simulation Flow

```
                Local MP4 Video
                       |
                       v
                  FFmpeg
                       |
                       | RTSP
                       v
                MediaMTX Server
                       |
                       |
                       v
       rtsp://localhost:8554/mystream
                       |
                       v
              OpenCV Application
                       |
              +--------+--------+
              |                 |
              v                 v
        RTSP Recorder    Motion Detection
              |
              v
            MP4
```

This provides a practical way to develop and test RTSP-based functionality without requiring camera hardware.

---

## Application Menu

When the application starts, the following menu is displayed:

```
1. RTSP Video Recorder
2. Video Frame Cutter
3. Motion Detection
4. Exit
```

---

## Project Structure

```
Video-Processing-Tool/
│
├── main.py
├── rtsp_recorder.py
├── video_cutter.py
├── motion_detection.py
├── utils.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── videos/
│   └── Local test videos
│
└── output/
    └── Generated video files
```

`videos/` and `output/` are intended for local/test media and generated files and are excluded from Git tracking.

---

## Module Description

### `main.py`

The main entry point of the application.

**Responsibilities:**
- Displays the application menu
- Accepts user input
- Routes the request to the selected functionality
- Handles application exit

**Menu:**
```
1. RTSP Video Recorder
2. Video Frame Cutter
3. Motion Detection
4. Exit
```

### `rtsp_recorder.py`

Implements RTSP video recording.

**Responsibilities:**
- Connecting to an RTSP stream
- Opening the stream using OpenCV
- Reading video frames
- Obtaining FPS
- Obtaining resolution
- Writing frames to an MP4 file
- Handling recording termination

### `video_cutter.py`

Implements frame-based video extraction.

**Responsibilities:**
- Opening the source video
- Reading video properties
- Obtaining source FPS
- Accepting start and end frame numbers
- Extracting the requested frame range
- Writing the extracted frames to an MP4 file

### `motion_detection.py`

Implements frame-by-frame motion detection.

**Responsibilities:**
- Opening a local video or RTSP source
- Processing frames sequentially
- Identifying changes between frames/background
- Reporting motion events
- Displaying the frame number associated with detected motion

### `utils.py`

Contains reusable helper functionality used across the application.

---

## Requirements

### Software
- Python 3.x
- OpenCV
- NumPy
- FFmpeg
- MediaMTX

### Operating System
The project is primarily developed and tested on Windows.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/AkramKhan543719/Video-Processing-Tool.git
```

Navigate to the project directory:

```bash
cd Video-Processing-Tool
```

### 2. Install Python Dependencies

Install the required Python packages:

```bash
py -m pip install -r requirements.txt
```

### FFmpeg Setup

FFmpeg is required for RTSP simulation.

A Windows build containing the following executables is required:
- `ffmpeg.exe`
- `ffprobe.exe`
- `ffplay.exe`

The FFmpeg executable should be available from its `bin` directory.

Verify the installation:
```bash
ffmpeg -version
```

A valid installation should display the installed FFmpeg version.

### MediaMTX Setup

MediaMTX is used as the local RTSP server.

Start MediaMTX from its installation directory:
```bash
mediamtx.exe
```

The RTSP server runs on:
```
rtsp://localhost:8554
```

---

## Running the Application

Start the application using:

```bash
py main.py
```

The menu will appear:

```
1. RTSP Video Recorder
2. Video Frame Cutter
3. Motion Detection
4. Exit

Enter Choice:
```

---

## Option 1 — RTSP Video Recorder

### Using a Real RTSP Camera

Provide the RTSP URL supplied by the camera:
```
rtsp://<camera-ip>/stream
```

The application connects to the stream and records the incoming frames.

### Using a Simulated RTSP Stream

A local video can be used instead of a physical camera.

**Step 1 — Start MediaMTX**
```bash
mediamtx.exe
```

**Step 2 — Publish the Local Video Using FFmpeg**

Example:
```bash
ffmpeg -re -stream_loop -1 -i "videos\videoplayback.mp4" -c copy -f rtsp rtsp://localhost:8554/mystream
```

The local video is continuously published as:
```
rtsp://localhost:8554/mystream
```

**Step 3 — Start the Application**
```bash
py main.py
```

Select `1` and enter:
```
rtsp://localhost:8554/mystream
```

Provide the desired output filename (e.g., `videoplayback_recorded.mp4`). The application records the RTSP stream into an MP4 file.

---

## Option 2 — Video Frame Cutter

Start the application:
```bash
py main.py
```

Select `2` and provide the required information:
- Video Path
- Start Frame
- End Frame

**Example:**
```
Video       : videos\videoplayback.mp4
Start Frame : 1500
End Frame   : 3000
```

The application generates a new MP4 containing the requested frame range.

**Example output:**
```
clip_1500_3000.mp4
```

---

## Option 3 — Motion Detection

Start the application:
```bash
py main.py
```

Select `3` and provide either a local video path or an RTSP URL.

**Local Video:**
```
videos\videoplayback.mp4
```

**RTSP Stream:**
```
rtsp://localhost:8554/mystream
```

The application processes the source frame by frame and reports motion events.

**Example:**
```
Processing video...
Motion detected at frame: 245
Motion detected at frame: 246
Motion detected at frame: 247
```

---

## RTSP Testing Architecture

The complete RTSP test environment can be represented as:

```
┌─────────────────────────┐
│     Local MP4 Video     │
│   videoplayback.mp4     │
└────────────┬────────────┘
             │
             │ Input
             ▼
┌─────────────────────────┐
│        FFmpeg           │
│   RTSP Stream Source    │
└────────────┬────────────┘
             │
             │ RTSP
             ▼
┌─────────────────────────┐
│       MediaMTX          │
│     RTSP Server         │
│       Port 8554         │
└────────────┬────────────┘
             │
             │
             │ rtsp://localhost:8554/mystream
             ▼
┌─────────────────────────┐
│   Video Processing      │
│       Tool              │
│                         │
│  ┌───────────────────┐  │
│  │ RTSP Recorder     │  │
│  └───────────────────┘  │
│                         │
│  ┌───────────────────┐  │
│  │ Motion Detection  │  │
│  └───────────────────┘  │
└────────────┬────────────┘
             │
             ▼
       Recorded MP4
```

---

## Data Flow

### RTSP Recording
```
RTSP URL
   ↓
OpenCV VideoCapture
   ↓
Read Frames
   ↓
Extract FPS & Resolution
   ↓
VideoWriter
   ↓
MP4 Output
```

### Video Cutting
```
Video File
   ↓
Open Video
   ↓
Read FPS
   ↓
Start Frame & End Frame
   ↓
Extract Frames
   ↓
Write New MP4
```

### Motion Detection
```
Video / RTSP
     ↓
Read Frame
     ↓
Motion Analysis
     ↓
Motion Detected?
     ↓
   YES
     ↓
Print Frame Number
```

---

## Output

Generated recordings and extracted video clips are stored locally in the `output/` directory.

**Example:**
```
output/
│
├── recorded_video.mp4
└── clip_1500_3000.mp4
```

Generated media files are intentionally excluded from Git tracking.

---

## Error Handling

The application handles common video-processing failures such as:
- Invalid video path
- Invalid RTSP URL
- Unable to open video source
- Unable to connect to RTSP stream
- Invalid frame range
- Unsupported or unavailable video source

---

## Technologies

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| OpenCV | Video capture and frame processing |
| NumPy | Numerical and image operations |
| FFmpeg | Video processing and RTSP simulation |
| MediaMTX | Local RTSP streaming server |
| Git | Version control |
| GitHub | Source code hosting |

---

## Development Workflow

The project follows a feature-based Git workflow.

```
feature/day3-video-processing
            │
            ▼
       development
            │
            ▼
           main
            │
            ▼
          GitHub
```

The feature branch is used for implementing and testing functionality before changes are promoted to the development and main branches.

---

## Current Scope

The current version focuses on three core video-processing capabilities:
1. RTSP stream recording
2. Frame-based video extraction
3. Motion detection

RTSP functionality can be tested either with a real RTSP camera or through local RTSP simulation using FFmpeg and MediaMTX.

---

## Future Enhancements

Potential improvements include:
- Timestamp-based video cutting
- Motion-triggered recording
- Automatic event clip generation
- Motion event logging
- Configurable motion sensitivity
- Multiple RTSP stream support
- Video metadata extraction
- Stream health monitoring
- Improved motion filtering
- Web-based monitoring interface
- Automated testing
- Configuration file support

---

## Author

**Akram Khan**  
B.Tech — Computer Science and Engineering (AI & ML)

---

## License

This project is developed for educational, experimental, and development purposes.