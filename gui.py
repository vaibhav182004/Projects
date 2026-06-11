import tkinter as tk
from tkinter import messagebox
from rideshare.engine import RideShareEngine

# Function signatures
lib.init_zones.argtypes = [ctypes.c_int]
lib.add_driver.argtypes = [ctypes.c_int]
lib.remove_driver.argtypes = [ctypes.c_int]
lib.get_driver_count.argtypes = [ctypes.c_int]
lib.get_driver_count.restype = ctypes.c_int
lib.get_total_zones.restype = ctypes.c_int
lib.find_nearest_driver.argtypes = [ctypes.c_int]
lib.find_nearest_driver.restype = ctypes.c_int
lib.simulate_rider.argtypes = [ctypes.c_int]
lib.simulate_rider.restype = ctypes.c_int
lib.advance_time.restype = None
lib.get_total_requests.restype = ctypes.c_int
lib.get_successful_rides.restype = ctypes.c_int
lib.get_missed_rides.restype = ctypes.c_int
lib.save_to_file.argtypes = [ctypes.c_char_p]
lib.load_from_file.argtypes = [ctypes.c_char_p]

zone_count = 10
engine = RideShareEngine(zones=zone_count)

def update_zone_display():
    for i in range(zone_count):
        drivers = engine.get_driver_count(i)
        zone_labels[i].config(text=f"Zone {i}: {drivers} drivers")
        zone_labels[i].config(bg="lightgreen" if drivers > 0 else "salmon")

def update_stats():
    s = engine.get_stats()
    total = s['requests']
    success = s['success']
    missed = s['missed']
    stats_label.config(text=f"🧾 Requests: {total} | ✅ Success: {success} | ❌ Missed: {missed}")

def add_driver_gui(zone):
    engine.add_driver(zone)
    update_zone_display()

def remove_driver_gui(zone):
    engine.remove_driver(zone)
    update_zone_display()

def simulate_rider():
    import random
    zone = random.randint(0, zone_count - 1)
    result = engine.simulate_rider(zone)
    if result == -1:
        messagebox.showinfo("Rider Request", f"No drivers found near zone {zone}.")
    else:
        messagebox.showinfo("Rider Request", f"Driver assigned from zone {result} for request in zone {zone}.")
    update_zone_display()
    update_stats()

def advance_time():
    engine.advance_time()
    update_zone_display()
    update_stats()

def save_state():
    engine.save_to_file("rideshare_state.txt")
    messagebox.showinfo("Save", "State saved.")

def load_state():
    engine.load_from_file("rideshare_state.txt")
    update_zone_display()
    update_stats()
    messagebox.showinfo("Load", "State loaded.")

# GUI setup
root = tk.Tk()
root.title("RideShare GUI")

tk.Label(root, text="🚖 RideShare Live View", font=("Helvetica", 16, "bold")).pack(pady=10)
zone_labels = []

for i in range(zone_count):
    frame = tk.Frame(root)
    frame.pack(pady=2)

    lbl = tk.Label(frame, text=f"Zone {i}: 0 drivers", width=20)
    lbl.pack(side=tk.LEFT)
    zone_labels.append(lbl)

    tk.Button(frame, text="Add Driver", command=lambda z=i: add_driver_gui(z)).pack(side=tk.LEFT, padx=2)
    tk.Button(frame, text="Remove Driver", command=lambda z=i: remove_driver_gui(z)).pack(side=tk.LEFT)

tk.Button(root, text="🚗 Simulate Rider", command=simulate_rider, bg="lightblue").pack(pady=5)
tk.Button(root, text="⏳ Advance Time", command=advance_time, bg="orange").pack(pady=5)
tk.Button(root, text="💾 Save State", command=save_state, bg="lightgray").pack(pady=2)
tk.Button(root, text="📂 Load State", command=load_state, bg="lightgray").pack(pady=2)

stats_label = tk.Label(root, text="", font=("Courier", 12), bg="white")
stats_label.pack(pady=5)

update_zone_display()
update_stats()
root.mainloop()
