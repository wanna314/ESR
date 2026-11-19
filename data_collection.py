from scope_header import DSOX1204G, self_test, load_waveforms
import time

scope = DSOX1204G()


# capturing multiple triggers
start = time.time()

scope.capture_on_trigger(filepath="data/19/varying_rf/2.87_-2.002", num_captures=10, channels=(1, 2), timeout_s=10, downsampling=10)

end = time.time()
print(f"Time taken: {end - start:.2f} seconds")

# capture what is on the scope
# scope.save_waveforms("data/13/varying_field", downsampling=10)