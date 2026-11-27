from scope_header import DSOX1204G, self_test, load_waveforms
import time

scope = DSOX1204G()


# capturing multiple triggers
start = time.time()

filepath = "data/25/recalibrate2/2.049"
N = 20

scope.capture_on_trigger(filepath=filepath, num_captures=N, channels=(1, 2), timeout_s=10, downsampling=1)

end = time.time()
print(f"Time taken: {end - start:.2f} seconds")