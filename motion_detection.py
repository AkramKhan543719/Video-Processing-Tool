import cv2
import os


# ==========================================================
# Open Video / RTSP Stream
# ==========================================================

def open_source(source):

    source = source.strip()

    # RTSP stream
    if source.lower().startswith("rtsp://"):

        print("\nRTSP stream detected.")

        cap = cv2.VideoCapture(source)

    # Local video file
    else:

        if not os.path.exists(source):

            print("\n❌ Video file not found.")

            return None

        print("\nVideo file detected.")

        cap = cv2.VideoCapture(source)

    if not cap.isOpened():

        print("\n❌ Could not open video source.")

        return None

    return cap


# ==========================================================
# Frame Differencing
# ==========================================================

def frame_differencing(cap):

    print("\n========================================")
    print("        FRAME DIFFERENCING")
    print("========================================")

    ret, previous_frame = cap.read()

    if not ret:

        print("\n❌ Could not read the first frame.")

        return

    frame_number = 1

    # Convert first frame to grayscale
    previous_gray = cv2.cvtColor(
        previous_frame,
        cv2.COLOR_BGR2GRAY
    )

    # Reduce small noise
    previous_gray = cv2.GaussianBlur(
        previous_gray,
        (5, 5),
        0
    )

    while True:

        ret, current_frame = cap.read()

        if not ret:

            break

        # Convert current frame to grayscale
        current_gray = cv2.cvtColor(
            current_frame,
            cv2.COLOR_BGR2GRAY
        )

        current_gray = cv2.GaussianBlur(
            current_gray,
            (5, 5),
            0
        )

        # --------------------------------------------------
        # Calculate absolute difference
        # --------------------------------------------------

        difference = cv2.absdiff(
            previous_gray,
            current_gray
        )

        # --------------------------------------------------
        # Threshold the difference
        # --------------------------------------------------

        _, threshold = cv2.threshold(
            difference,
            25,
            255,
            cv2.THRESH_BINARY
        )

        # --------------------------------------------------
        # Remove small noise
        # --------------------------------------------------

        threshold = cv2.dilate(
            threshold,
            None,
            iterations=2
        )

        # --------------------------------------------------
        # Find changed regions
        # --------------------------------------------------

        contours, _ = cv2.findContours(
            threshold,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        motion_detected = False

        for contour in contours:

            area = cv2.contourArea(contour)

            # Ignore very small changes
            if area < 500:

                continue

            motion_detected = True

            x, y, w, h = cv2.boundingRect(
                contour
            )

            cv2.rectangle(
                current_frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        if motion_detected:

            print(
                f"Motion detected at frame: {frame_number}"
            )

            cv2.putText(
                current_frame,
                "MOTION DETECTED",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        else:

            cv2.putText(
                current_frame,
                "NO MOTION",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        cv2.putText(
            current_frame,
            f"Frame: {frame_number}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow(
            "Motion Detection - Frame Differencing",
            current_frame
        )

        cv2.imshow(
            "Motion Mask",
            threshold
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            break

        # Current frame becomes previous frame
        previous_gray = current_gray

        frame_number += 1

    cv2.destroyAllWindows()


# ==========================================================
# MOG2 Background Subtraction
# ==========================================================

def mog2_detection(cap):

    print("\n========================================")
    print("       MOG2 BACKGROUND SUBTRACTION")
    print("========================================")

    # Create background subtractor
    background_subtractor = cv2.createBackgroundSubtractorMOG2(
        history=500,
        varThreshold=25,
        detectShadows=True
    )

    frame_number = 0

    while True:

        ret, frame = cap.read()

        if not ret:

            break

        # --------------------------------------------------
        # Generate foreground mask
        # --------------------------------------------------

        mask = background_subtractor.apply(
            frame
        )

        # --------------------------------------------------
        # Remove noise
        # --------------------------------------------------

        _, mask = cv2.threshold(
            mask,
            200,
            255,
            cv2.THRESH_BINARY
        )

        mask = cv2.dilate(
            mask,
            None,
            iterations=2
        )

        # --------------------------------------------------
        # Find foreground regions
        # --------------------------------------------------

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        motion_detected = False

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < 500:

                continue

            motion_detected = True

            x, y, w, h = cv2.boundingRect(
                contour
            )

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        if motion_detected:

            print(
                f"Motion detected at frame: {frame_number}"
            )

            cv2.putText(
                frame,
                "MOTION DETECTED",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        else:

            cv2.putText(
                frame,
                "NO MOTION",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        cv2.putText(
            frame,
            f"Frame: {frame_number}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow(
            "Motion Detection - MOG2",
            frame
        )

        cv2.imshow(
            "Foreground Mask",
            mask
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            break

        frame_number += 1

    cv2.destroyAllWindows()


# ==========================================================
# Main Motion Detection Function
# ==========================================================

def detect_motion():

    print("\n========================================")
    print("          MOTION DETECTION")
    print("========================================")

    source = input(
        "\nEnter Video Path or RTSP URL : "
    ).strip()

    cap = open_source(source)

    if cap is None:

        return

    print("\nSelect Motion Detection Algorithm")

    print("\n1. Frame Differencing")
    print("2. Background Subtraction (MOG2)")

    choice = input(
        "\nEnter Choice : "
    ).strip()

    if choice == "1":

        frame_differencing(cap)

    elif choice == "2":

        mog2_detection(cap)

    else:

        print("\n❌ Invalid Choice.")

    cap.release()

    cv2.destroyAllWindows()

    print("\nMotion detection completed.")