# RideShare Project

This is a minimal rideshare simulation with a C core and a Python GUI.

Quick start

1. Build the native library:

```sh
sh build.sh
```

2. Run the GUI:

```sh
python3 gui.py
```

3. Run the smoke test:

```sh
python3 test_rideshare.py
```

Files added

- `rideshare/engine.py` — Python wrapper around the C library
- `build.sh`, `Makefile` — build helpers
- `test_rideshare.py` — smoke test for the wrapper

