# Build A Ping Monitor in 10 Lines of Code
A simple ping monitor implemented in just 10 lines of code.

## Overview
This project demonstrates how to create a lightweight ping monitor using minimal code. It is perfect for developers who need a quick solution for monitoring network availability without the complexity of larger frameworks.

## Features
- Minimalistic design with only 10 lines of code.
- Easy to understand and modify.
- No external dependencies required.

## Project Structure
```
build-a-ping-monitor/
├── ping_monitor.py        # Core ping monitoring logic
├── examples/
│   └── demo_ping.py      # Example usage of the ping monitor
└── README.md
```

## How it works
The core functionality of the ping monitor is encapsulated in a single Python script. It uses the `os` module to execute ping commands and checks the response to determine if the target host is reachable.

## Installation
```bash
git clone git@github-dorian:dorian-sotpyrc/build-a-ping-monitor.git
cd build-a-ping-monitor
```

## Usage
To run the ping monitor, execute:
```bash
python3 ping_monitor.py <hostname>
```
For example:
```bash
python3 ping_monitor.py google.com
```

To see a simple usage example, run:
```bash
python3 examples/demo_ping.py
```

## Tests
To run tests (if any are added in the future), use:
```bash
python -m unittest
```

## PLEX article & Medium
This repo is explained in more detail in the PLEX article:
https://plexdata.online/post/build-a-ping-monitor-in-10-lines-of-code

You can also follow Dorian’s broader writing on Medium:
https://medium.com/@doriansotpyrc

## Roadmap / Extensions
- Add support for multiple hosts.
- Implement logging for ping results.
- Create a web interface for monitoring.

## SEO Keywords
ping monitor, network monitoring, Python, lightweight tool, simple script, PLEX, Dorian Sotpyrc

## License
MIT