import cv2
import mediapipe as mp
import os
import json

def process_images_with_pose(input_folder, output_folder):

    # Initialize MediaPipe
    mp_pose = mp.solutions.pose
    mp_drawing = mp.solutions.drawing_utils
    mp_drawing_styles = mp.solutions.drawing_styles

    # Create output folder
    os.makedirs(output_folder, exist_ok=True)

    # Get image files
    image_files = [
        f for f in os.listdir(input_folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    image_files.sort()

    print("=" * 60)
    print("POSE ESTIMATION")
    print("=" * 60)
    print(f"Total Images: {len(image_files)}")
    print("=" * 60)

    all_annotations = {}

    with mp_pose.Pose(
        static_image_mode=True,
        model_complexity=2,
        min_detection_confidence=0.5
    ) as pose:

        for idx, filename in enumerate(image_files):

            input_path = os.path.join(input_folder, filename)

            image = cv2.imread(input_path)

            if image is None:
                continue

            # Convert BGR to RGB
            image_rgb = cv2.cvtColor(
                image,
                cv2.COLOR_BGR2RGB
            )

            # Pose estimation
            results = pose.process(image_rgb)

            # Create annotated image
            annotated_image = image.copy()

            if results.pose_landmarks:

                # Draw landmarks
                mp_drawing.draw_landmarks(
                    annotated_image,
                    results.pose_landmarks,
                    mp_pose.POSE_CONNECTIONS,
                    landmark_drawing_spec=
                    mp_drawing_styles.get_default_pose_landmarks_style()
                )

                # Save landmark data
                landmarks_data = []

                image_height, image_width = image.shape[:2]

                for landmark_id, landmark in enumerate(
                    results.pose_landmarks.landmark
                ):

                    landmarks_data.append({

                        "id": landmark_id,

                        "name":
                        mp_pose.PoseLandmark(landmark_id).name,

                        "x": landmark.x,
                        "y": landmark.y,
                        "z": landmark.z,

                        "visibility":
                        landmark.visibility,

                        "x_pixel":
                        int(landmark.x * image_width),

                        "y_pixel":
                        int(landmark.y * image_height)
                    })

                all_annotations[filename] = {

                    "image_width": image_width,

                    "image_height": image_height,

                    "landmarks": landmarks_data
                }

            else:

                cv2.putText(
                    annotated_image,
                    "NO POSE DETECTED",
                    (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2
                )

            # Save annotated image
            output_path = os.path.join(
                output_folder,
                f"annotated_{filename}"
            )

            cv2.imwrite(output_path, annotated_image)

            if (idx + 1) % 50 == 0:
                print(f"Processed {idx + 1} images")

    # Save JSON
    json_path = os.path.join(
        output_folder,
        "pose_annotations.json"
    )

    with open(json_path, "w") as f:
        json.dump(all_annotations, f, indent=2)

    print("\nPose estimation complete.")
    print(f"Annotated images saved in:\n{output_folder}")
    print(f"JSON saved at:\n{json_path}")


if __name__ == "__main__":

    input_folder = r""

    output_folder = r""

    process_images_with_pose(input_folder, output_folder)

    input("\nPress Enter to exit...")