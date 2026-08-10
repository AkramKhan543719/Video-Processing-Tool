import cv2
import os


def cut_video_by_frames():

    print("\n========================================")
    print("           VIDEO FRAME CUTTER")
    print("========================================")

    # --------------------------------------------------
    # Get Video Path
    # --------------------------------------------------

    video_path = input("\nEnter Video File Path : ").strip()

    if not os.path.exists(video_path):

        print("\n❌ Video file not found.")

        return

    # --------------------------------------------------
    # Open Video
    # --------------------------------------------------

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():

        print("\n❌ Could not open video.")

        return

    # --------------------------------------------------
    # Get Video Information
    # --------------------------------------------------

    fps = cap.get(cv2.CAP_PROP_FPS)

    total_frames = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    width = int(
        cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    )

    height = int(
        cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    )

    print("\n========================================")
    print("           VIDEO INFORMATION")
    print("========================================")

    print(f"FPS            : {fps:.2f}")
    print(f"Total Frames   : {total_frames}")
    print(f"Resolution     : {width} x {height}")

    # --------------------------------------------------
    # Get Frame Range
    # --------------------------------------------------

    try:

        start_frame = int(
            input("\nEnter Start Frame : ")
        )

        end_frame = int(
            input("Enter End Frame   : ")
        )

    except ValueError:

        print("\n❌ Frame numbers must be integers.")

        cap.release()

        return

    # --------------------------------------------------
    # Validate Frame Range
    # --------------------------------------------------

    if start_frame < 0:

        print("\n❌ Start frame cannot be negative.")

        cap.release()

        return

    if end_frame < start_frame:

        print("\n❌ End frame must be greater than start frame.")

        cap.release()

        return

    if start_frame >= total_frames:

        print("\n❌ Start frame is outside the video.")

        cap.release()

        return

    if end_frame >= total_frames:

        end_frame = total_frames - 1

        print(
            f"\n⚠ End frame adjusted to {end_frame}."
        )

    # --------------------------------------------------
    # Output File
    # --------------------------------------------------

    output_folder = "output"

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    output_name = (
        f"clip_{start_frame}_{end_frame}.mp4"
    )

    output_path = os.path.join(
        output_folder,
        output_name
    )

    # --------------------------------------------------
    # Create Video Writer
    # --------------------------------------------------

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

    # --------------------------------------------------
    # Move to Start Frame
    # --------------------------------------------------

    cap.set(
        cv2.CAP_PROP_POS_FRAMES,
        start_frame
    )

    print("\n========================================")
    print("            CUTTING VIDEO")
    print("========================================")

    frames_written = 0

    # --------------------------------------------------
    # Extract Selected Frame Range
    # --------------------------------------------------

    for frame_number in range(
        start_frame,
        end_frame + 1
    ):

        ret, frame = cap.read()

        if not ret:

            print(
                f"\n⚠ Could not read frame {frame_number}."
            )

            break

        writer.write(frame)

        frames_written += 1

        # Display current frame
        cv2.imshow(
            "Video Cutter",
            frame
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            print("\n⚠ Cutting stopped by user.")

            break

    # --------------------------------------------------
    # Release Resources
    # --------------------------------------------------

    cap.release()

    writer.release()

    cv2.destroyAllWindows()

    # --------------------------------------------------
    # Result
    # --------------------------------------------------

    print("\n========================================")
    print("         VIDEO CUT COMPLETED")
    print("========================================")

    print(f"Original FPS   : {fps:.2f}")
    print(f"Start Frame    : {start_frame}")
    print(f"End Frame      : {end_frame}")
    print(f"Frames Written : {frames_written}")
    print(f"Output         : {output_path}")

    print("========================================")