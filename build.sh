#!/bin/bash

echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "Building executable..."
pyinstaller --onefile --windowed --name "ExperimentProtocolGenerator" test.py

echo ""
echo "Build complete! Check the dist folder for ExperimentProtocolGenerator.exe"
