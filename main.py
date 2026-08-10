"""
main.py
------------------------------------------------
Video Processing Tool
Author      : Akram Khan
------------------------------------------------

Features:
1. RTSP Video Recorder
2. Video Frame Cutter
3. Motion Detection
4. Exit
"""

from rtsp_recorder import record_rtsp_stream
from video_cutter import cut_video_by_frames
from motion_detection import detect_motion


# ==========================================================
# Main Menu
# ==========================================================

def main():

    while True:

        print("\n")
        print("=" * 55)
        print("              VIDEO PROCESSING TOOL")
        print("=" * 55)

        print("\n1. RTSP Video Recorder")
        print("2. Video Frame Cutter")
        print("3. Motion Detection")
        print("4. Exit")

        choice = input("\nEnter Choice : ").strip()

        # --------------------------------------------------
        # RTSP Video Recorder
        # --------------------------------------------------

        if choice == "1":

            record_rtsp_stream()

        # --------------------------------------------------
        # Video Frame Cutter
        # --------------------------------------------------

        elif choice == "2":

            cut_video_by_frames()

        # --------------------------------------------------
        # Motion Detection
        # --------------------------------------------------

        elif choice == "3":

            detect_motion()

        # --------------------------------------------------
        # Exit
        # --------------------------------------------------

        elif choice == "4":

            print("\nThank You!")
            print("Exiting Video Processing Tool...")

            break

        # --------------------------------------------------
        # Invalid Choice
        # --------------------------------------------------

        else:

            print("\n❌ Invalid Choice.")
            print("Please select a valid option.")


# ==========================================================
# Driver Code
# ==========================================================

if __name__ == "__main__":

    main()