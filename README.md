# Browser Tab Opener (Python)

A lightweight Python script that continuously opens a shuffled list of websites along with a random image in new browser tabs. Built purely with Python's standard library—no external dependencies required.

> **Warning:** This script runs in an infinite loop (`while True:`). Leaving it running will steadily consume RAM and can eventually slow down or freeze your browser/PC. Use responsibly and only on your own machine.

## How It Works
- Shuffles a predefined list of URLs (`google`, `instagram`, `youtube`, `twitter`) using `random.sample()`.
- Opens each link in a new browser tab with a short `0.5s` delay between tabs.
- Appends a random query parameter to `picsum.photos` to bypass browser caching and load a fresh image each round.
- Repeats continuously with a `2s` pause between cycles.

## Requirements
- Python 3.x (uses only built-in modules: `random`, `time`, `webbrowser`)

## Usage

### Run in a terminal (easy to stop)
```bash
python opener.py
