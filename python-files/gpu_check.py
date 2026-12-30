import cupy as cp

device_count = cp.cuda.runtime.getDeviceCount()

print("Available GPUs:", device_count)

free_memory, total_memory = cp.cuda.runtime.memGetInfo()

print("Total GPU memory:",
      round(total_memory / (1024**3), 2), "GB")

print("Free GPU memory:",
      round(free_memory / (1024**3), 2), "GB")



def gpu_memory_status():

    free_memory, total_memory = (
        cp.cuda.runtime.memGetInfo()
    )

    used_memory = total_memory - free_memory

    print("GPU MEMORY STATUS")
    print("-----------------")

    print(
        f"Total: {total_memory / 1024**3:.2f} GB"
    )

    print(
        f"Used: {used_memory / 1024**3:.2f} GB"
    )

    print(
        f"Free: {free_memory / 1024**3:.2f} GB"
    )

    print(
        f"Utilization: {used_memory / total_memory * 100:.1f}%"
    )




    
gpu_memory_status()
