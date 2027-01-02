# Badminton Match Analyst

Analyses a badminton singles rally video: tracks the shuttle and both players,
detects and classifies strokes, and writes a short data-backed match report.

Status: work in progress. Video reading and the TrackNetV3 setup are done.

## Setup (Windows, Python 3.13)

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Usage

Print a video's properties and save its first frame to `outputs/`:

```powershell
.venv\Scripts\python -m src.video_io data\rally.mp4
```

Shuttle tracking needs a GPU. Open `notebooks/01_tracknet_setup.ipynb` in Google Colab.

Videos, model weights and generated outputs are not included in this repository.
