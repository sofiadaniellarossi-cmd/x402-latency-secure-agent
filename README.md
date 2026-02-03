import time

def agent_a_request():
    """Agent A sends a data request and records the start timestamp."""
    print("Agent A: Requesting data.")
    return time.time()

def agent_b_respond():
    """Agent B processes the request and responds after a simulated delay."""
    time.sleep(0.5)  # Simulated network latency in seconds
    print("Agent B: Data delivered.")
    return time.time()

# Main execution flow
start_time = agent_a_request()
end_time = agent_b_respond()

latency_ms = (end_time - start_time) * 1000  # Convert to milliseconds
print(f"Detected latency: {latency_ms:.0f} ms")

# Decision logic for x402 payment
threshold_ms = 300  # Maximum acceptable latency (300 ms)

if latency_ms < threshold_ms:
    print("✅ Latency within safe threshold — executing immediate x402 payment.")
else:
    iou_amount_usd = 0.05  # Example IOU amount in USD/stablecoin
    print(f"⚠️ Latency exceeded safe threshold — payment deferred.")
    print(f"   Service continues. IOU issued for {iou_amount_usd} USD.")
    print("   Final settlement will occur when latency drops below threshold.")
