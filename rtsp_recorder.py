import cv2
import os
import time


def record_rtsp_stream():

    print("\n========================================")
    print("          RTSP VIDEO RECORDER")
    print("========================================")

    # Get RTSP URL
    rtsp_url = input("\nEnter RTSP URL : ").strip()

    if not rtsp_url:
        print("\n❌ RTSP URL cannot be empty.")
        return

    # Output file name
    output_name = input(
        "Enter Output File Name [recorded_video.mp4] : "
    ).strip()

    if not output_name:
        output_name = "recorded_video.mp4"

    if not output_name.lower().endswith(".mp4"):
        output_name += ".mp4"

    output_folder = "output"

    os.makedirs(output_folder, exist_ok=True)

    output_path = os.path.join(
        output_folder,
        output_name
    )

    print("\nConnecting to RTSP stream...")

    # Open RTSP stream
    cap = cv2.VideoCapture(rtsp_url)

    if not cap.isOpened():

        print("\n❌ Could not connect to RTSP stream.")

        return

    # Get FPS
    fps = cap.get(cv2.CAP_PROP_FPS)

    # Get resolution
    width = int(
        cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    )

    height = int(
        cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    )

    # Some RTSP streams may not provide FPS correctly
    if fps <= 0:

        fps = 30.0

    print("\n========================================")
    print("        STREAM INFORMATION")
    print("========================================")

    print(f"FPS        : {fps:.2f}")
    print(f"Resolution : {width} x {height}")
    print(f"Output     : {output_path}")

    print("========================================")

    # MP4 codec
    fourcc = cv2.VideoWriter_fourcc(
        *"mp4v"
    )

    writer = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        (width, height)
    )

    if not writer.isOpened():

        print("\n❌ Could not create output video.")

        cap.release()

        return

    print("\nRecording started...")
    print("Press Q to stop recording.")

    frame_count = 0

    start_time = time.time()

    while True:

        ret, frame = cap.read()

        if not ret:

            print("\n❌ Unable to read frame.")

            break

        # Write frame to output video
        writer.write(frame)

        frame_count += 1

        # Display stream
        cv2.imshow(
            "RTSP Recorder",
            frame
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            break

    # Release resources
    cap.release()

    writer.release()

    cv2.destroyAllWindows()

    elapsed_time = time.time() - start_time

    print("\n========================================")
    print("       RECORDING COMPLETED")
    print("========================================")

    print(f"Frames Recorded : {frame_count}")
    print(f"Duration        : {elapsed_time:.2f} seconds")
    print(f"FPS             : {fps:.2f}")
    print(f"Resolution      : {width} x {height}")
    print(f"Saved To        : {output_path}")

    print("========================================")