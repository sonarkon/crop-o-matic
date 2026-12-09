#!/bin/bash
# Double-click: starts Crop-o-Matic and opens it in the browser.
cd "$(dirname "$0")"
(sleep 1; open "http://127.0.0.1:8765/") &
exec python3 serve.py
