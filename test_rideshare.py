import ctypes

from rideshare.engine import RideShareEngine

engine = RideShareEngine(zones=5)
print('zone0 drivers before:', engine.get_driver_count(0))
engine.add_driver(0)
print('zone0 drivers after add:', engine.get_driver_count(0))
res = engine.simulate_rider(0)
print('simulate_rider result:', res)
print('requests, success, missed:', engine.get_stats())
