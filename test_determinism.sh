#!/bin/sh
# Determinism check: running main.py twice into two fresh output dirs
# must produce byte-identical entry.txt files.
set -e
cd "$(dirname "$0")"
rm -rf /tmp/ys-det-a /tmp/ys-det-b
mkdir -p /tmp/ys-det-a /tmp/ys-det-b
MAKEFUN_OUTPUT_DIR=/tmp/ys-det-a python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/ys-det-b python3 main.py
cmp /tmp/ys-det-a/entry.txt /tmp/ys-det-b/entry.txt
cmp /tmp/ys-det-a/entry.txt entry.txt
echo "determinism PASS"
