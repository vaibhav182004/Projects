# Projects

A collection of projects written primarily in Python with C implementations. This repository contains various computational and software engineering projects demonstrating proficiency in multiple programming languages.

## Technology Stack

- **Python** (60.3%) - Primary implementation language
- **C** (35.5%) - Performance-critical modules and systems programming
- **Shell** (3.9%) - Build and automation scripts
- **Makefile** (0.3%) - Build configuration

## Overview

This repository serves as a portfolio of diverse projects spanning different domains and complexity levels. Projects leverage Python for rapid development and prototyping, while utilizing C for performance-sensitive components requiring lower-level system access and optimization.

## Projects

### RideShare Project
A minimal rideshare simulation with a C core and a Python GUI.

**Quick Start:**
1. Build the native library: `sh build.sh`
2. Run the GUI: `python3 gui.py`
3. Run the smoke test: `python3 test_rideshare.py`

**Key Files:**
- `rideshare/engine.py` — Python wrapper around the C library
- `build.sh`, `Makefile` — build helpers
- `test_rideshare.py` — smoke test for the wrapper

## Contents

Explore the various project directories to see implementations of different algorithms, data structures, and applications.

---

*Created: June 2026*
