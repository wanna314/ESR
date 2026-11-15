from scope_header import DSOX1204G, self_test, load_waveforms
import time

scope = DSOX1204G()


# capturing multiple triggers
start = time.time()
scope.capture_on_trigger(filepath="data/13/varying_field/2.082", num_captures=20, channels=(1, 2), timeout_s=10, downsampling=10)
end = time.time()
print(f"Time taken: {end - start:.2f} seconds")

# capture what is on the scope
# scope.save_waveforms("data/13/varying_field", downsampling=10)