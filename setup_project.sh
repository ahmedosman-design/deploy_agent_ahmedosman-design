#!/bin/bash

# ==========================================
# Student Attendance Tracker - Setup Script
# Author: Ahmed Osman
# ==========================================

# -------- 1. Validate Input Argument --------

if [ -z "$1" ]; then
    echo "Usage: ./setup_project.sh <project_suffix>"
    exit 1
fi

PROJECT_NAME="attendance_tracker_$1"
# -------- 2. Trap SIGINT (Ctrl+C) --------

cleanup() {
    echo ""
    echo "Interrupt detected. Archiving project..."

    if [ -d "$PROJECT_NAME" ]; then
        tar -czf "${PROJECT_NAME}_archive.tar.gz" "$PROJECT_NAME"
        rm -rf "$PROJECT_NAME"
        echo "Archive created and incomplete directory removed."
    fi

    exit 1
}

trap cleanup SIGINT

# Prevent overwriting existing directory
if [ -d "$PROJECT_NAME" ]; then
    echo "Error: Directory $PROJECT_NAME already exists."
    exit 1
fi
# -------- 3. Create Project Structure --------

echo "Creating project structure..."

mkdir -p "$PROJECT_NAME/Helpers"
mkdir -p "$PROJECT_NAME/reports"

# Create main python file
touch "$PROJECT_NAME/attendance_checker.py"

# Create reports log file
touch "$PROJECT_NAME/reports/reports.log"

# Create config.json with default content
cat <<EOF > "$PROJECT_NAME/Helpers/config.json"
{
    "thresholds": {
        "warning": 75,
        "failure": 50
    },
    "run_mode": "live",
    "total_sessions": 15
}
EOF

# Create assets.csv with sample data
cat <<EOF > "$PROJECT_NAME/Helpers/assets.csv"
Email,Names,Attendance Count,Absence Count
alice@example.com,Alice Johnson,14,1
bob@example.com,Bob Smith,7,8
charlie@example.com,Charlie Davis,4,11
diana@example.com,Diana Prince,15,0
EOF



echo "Project structure created."

