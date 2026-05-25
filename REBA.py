import json
import numpy as np
import csv
import os


class REBACalculator:

    def __init__(self):

        self.table_c = [

            [1,1,1,2,3,3,4,5,6,7,7,7],
            [1,2,2,3,4,4,5,6,6,7,7,8],
            [2,3,3,3,4,5,6,7,7,8,8,8],
            [3,4,4,4,5,6,7,8,8,9,9,9],
            [4,4,4,5,6,7,8,8,9,9,9,9],
            [6,6,6,7,8,8,9,9,10,10,10,10],
            [7,7,7,8,9,9,9,10,10,11,11,11],
            [8,8,8,9,10,10,10,10,10,11,11,11],
            [9,9,9,10,10,10,11,11,11,12,12,12],
            [10,10,10,11,11,11,11,12,12,12,12,12],
            [11,11,11,11,12,12,12,12,12,12,12,12],
            [12,12,12,12,12,12,12,12,12,12,12,12]
        ]

    def calculate_angle(self, point1, point2, point3):

        a = np.array(point1)
        b = np.array(point2)
        c = np.array(point3)

        ba = a - b
        bc = c - b

        cosine_angle = np.dot(ba, bc) / (
            np.linalg.norm(ba) *
            np.linalg.norm(bc) + 1e-6
        )

        angle = np.arccos(
            np.clip(cosine_angle, -1.0, 1.0)
        )

        return np.degrees(angle)

    def calculate_reba_score(self, landmarks):

        # Example trunk angle
        shoulder = [
            landmarks[11]["x"],
            landmarks[11]["y"]
        ]

        hip = [
            landmarks[23]["x"],
            landmarks[23]["y"]
        ]

        knee = [
            landmarks[25]["x"],
            landmarks[25]["y"]
        ]

        trunk_angle = self.calculate_angle(
            shoulder,
            hip,
            knee
        )

        # Simplified scoring
        if trunk_angle < 20:
            score = 2

        elif trunk_angle < 60:
            score = 5

        else:
            score = 8

        return score

    def get_risk_level(self, score):

        if score == 1:
            return "Negligible"

        elif 2 <= score <= 3:
            return "Low"

        elif 4 <= score <= 7:
            return "Medium"

        elif 8 <= score <= 10:
            return "High"

        else:
            return "Very High"


def process_reba_analysis(
    json_file,
    output_csv
):

    # Load JSON
    with open(json_file, "r") as f:
        annotations = json.load(f)

    calculator = REBACalculator()

    results = []

    print("=" * 60)
    print("REBA ANALYSIS")
    print("=" * 60)

    for idx, (filename, data) in enumerate(
        annotations.items()
    ):

        landmarks = data["landmarks"]

        reba_score = calculator.calculate_reba_score(
            landmarks
        )

        risk_level = calculator.get_risk_level(
            reba_score
        )

        results.append({

            "filename": filename,

            "frame_number": idx + 1,

            "reba_score": reba_score,

            "risk_level": risk_level
        })

    # Save CSV
    with open(output_csv, "w", newline="") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "filename",
                "frame_number",
                "reba_score",
                "risk_level"
            ]
        )

        writer.writeheader()

        writer.writerows(results)

    scores = [
        r["reba_score"]
        for r in results
    ]

    print(f"\nFrames Processed: {len(results)}")

    print(f"Average REBA Score: {np.mean(scores):.2f}")

    print(f"Maximum REBA Score: {max(scores)}")

    print(f"Minimum REBA Score: {min(scores)}")

    print(f"\nCSV Saved At:\n{output_csv}")


if __name__ == "__main__":

    json_file = r""

    output_csv = r""

    process_reba_analysis(
        json_file,
        output_csv
    )

    input("\nPress Enter to exit...")