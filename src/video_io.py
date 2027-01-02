"""Read video files: basic properties and frame-by-frame access."""

import sys
from pathlib import Path

import cv2


def open_video(path):
    """Open a video, or raise an error if it cannot be read."""
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        cap.release()
        if not Path(path).is_file():
            raise FileNotFoundError(f"Video not found: {path}")
        raise ValueError(f"Damaged or unsupported video: {path}")
    return cap


def video_info(path):
    """Return fps, width, height and frame count from the file's metadata."""
    cap = open_video(path)
    info = {
        "fps": cap.get(cv2.CAP_PROP_FPS),
        "width": int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        "height": int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        "frames": int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
    }
    cap.release()
    return info


def read_frames(path):
    """Yield frames one by one as BGR arrays of shape (height, width, 3)."""
    cap = open_video(path)
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            yield frame
    finally:
        # Runs even if the caller stops before the last frame.
        cap.release()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python -m src.video_io VIDEO")
    video_path = Path(sys.argv[1])
    print(video_info(video_path))

    first_frame = next(read_frames(video_path))
    output_path = Path("outputs") / f"{video_path.stem}_first_frame.png"
    output_path.parent.mkdir(exist_ok=True)
    if not cv2.imwrite(str(output_path), first_frame):
        sys.exit(f"Could not write {output_path}")
    print(f"Saved {output_path}")
