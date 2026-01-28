from flask import Flask, request, jsonify
import time
import io
import base64
import matplotlib.pyplot as plt
import numpy as np

app = Flask(__name__)

# ---------------- Algorithms ---------------- #

def bubble_sort(n):
    arr = list(range(n, 0, -1))
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

def linear_search(n):
    arr = list(range(n))
    target = n - 1
    for x in arr:
        if x == target:
            return

def binary_search(n):
    arr = list(range(n))
    target = n - 1
    low, high = 0, n - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

def nested_loop(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1

def exponential_demo(n):
    # Safety cap
    if n > 25:
        n = 25

    def recurse(k):
        if k == 0:
            return
        recurse(k - 1)
        recurse(k - 1)

    recurse(n)

ALGORITHMS = {
    "bubble": bubble_sort,
    "linear": linear_search,
    "binary": binary_search,
    "nested": nested_loop,
    "exponential": exponential_demo
}

# ---------------- Endpoint ---------------- #

@app.route("/analyze")
def analyze():
    algo = request.args.get("algo", "").lower()
    n = int(request.args.get("n", 100))
    steps = int(request.args.get("steps", 5))

    if algo not in ALGORITHMS:
        return jsonify({"error": "Unsupported algorithm"}), 400

    algo_fn = ALGORITHMS[algo]

    input_sizes = np.linspace(1, n, steps, dtype=int)
    execution_times = []

    analysis_start = time.time()

    for size in input_sizes:
        start = time.time()
        algo_fn(size)
        end = time.time()
        execution_times.append(end - start)

    total_time = time.time() - analysis_start

    # ---------------- Plot ---------------- #
    plt.figure()
    plt.plot(input_sizes, execution_times, marker="o")
    plt.xlabel("Input Size (n)")
    plt.ylabel("Execution Time (seconds)")
    plt.title(f"Time Complexity Analysis: {algo}")
    plt.grid(True)

    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format="png")
    plt.close()
    img_buffer.seek(0)

    img_base64 = base64.b64encode(img_buffer.read()).decode("utf-8")

    # ---------------- Response ---------------- #
    response = {
        "algorithm": algo,
        "n": n,
        "steps": steps,
        "input_sizes": input_sizes.tolist(),
        "execution_times": execution_times,
        "total_analysis_time": total_time,
        "graph_base64": img_base64
    }

    return jsonify(response)

# ---------------- Run ---------------- #

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)
