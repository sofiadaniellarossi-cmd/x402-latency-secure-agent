import time

def agent_a_request():
    """ Agent A sends request and records start time """
    print("Agent A: Requesting data.")
    return time.time()

def agent_b_respond():
    """ Agent B processes and responds after delay """
    time.sleep(0.5)  # Simulated network delay
    return time.time()

# Execution flow
request_time = agent_a_request()
response_time = agent_b_respond()
latency_ms = (response_time - request_time) * 1000

print(f"Latency: {latency_ms:.0f} milliseconds")

# Decision engine
if latency_ms < 300:
    print("✅ Latency within threshold — execute x402 payment.")
else:
    print("⚠️ Latency exceeded — payment deferred, service IOU issued.")
