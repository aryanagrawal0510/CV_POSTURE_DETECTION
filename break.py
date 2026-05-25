import cv2
import os

def video_to_images(video_path, output_folder, frame_interval=30):
    """
    Convert video into image frames.
    """

    # Create output folder
    os.makedirs(output_folder, exist_ok=True)

    # Open video
    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        print("Error: Could not open video.")
        return

    # Video information
    fps = video.get(cv2.CAP_PROP_FPS)
    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

    print("=" * 60)
    print("VIDEO TO IMAGE CONVERSION")
    print("=" * 60)
    print(f"FPS: {fps}")
    print(f"Total Frames: {total_frames}")
    print("=" * 60)

    frame_count = 0
    saved_count = 0

    while True:

        success, frame = video.read()

        if not success:
            break

        # Save frame at interval
        if frame_count % frame_interval == 0:

            filename = os.path.join(
                output_folder,
                f"frame_{saved_count:06d}.jpg"
            )

            cv2.imwrite(filename, frame)

            saved_count += 1

        frame_count += 1

    video.release()

    print(f"\nTotal frames saved: {saved_count}")
    print(f"Saved in: {output_folder}")


if __name__ == "__main__":

    video_path = r""

    output_folder = r""

    # 30 = approximately 1 FPS for 30fps video
    video_to_images(video_path, output_folder, frame_interval=30)

    input("\nPress Enter to exit...")