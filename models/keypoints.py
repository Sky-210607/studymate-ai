def extract_keypoints(summary):
    sentences = summary.split(". ")

    points = []

    for sentence in sentences:
        if sentence.strip():
            points.append(f"• {sentence.strip()}")

    return "\n".join(points)