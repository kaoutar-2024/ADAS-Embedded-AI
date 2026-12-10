# Recorded Image Analysis

Offline educational image analysis on synthetic geometric images. This baseline measures image processing latency; it is not an ADAS detector.

## Run

```sh
pip install -r requirements.txt
python -m streamlit run app.py
pytest -q
```

## Architecture

```mermaid
flowchart LR
 A[Offline sample] --> B[Analysis model]
 B --> C[Streamlit display]
 B --> D[Unit tests]
```

## Status
Initial educational baseline. Tests and dashboard execution pending verification. Advanced technologies in the repository title are not implemented yet.
