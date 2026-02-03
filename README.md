import time
import random

# Estado persistente (simulado)
high_latency_streak = 0
SECURITY_UPGRADE_TRIGGER = 3          # Número de latencias altas consecutivas para activar upgrade
current_security_level = 1             # Nivel inicial de protección (1 = básico)
security_modules = []                  # Lista de módulos de seguridad activados

def agent_request():
    """Client Agent initiates a service request and records start timestamp."""
    print("Client Agent: Initiating service request...")
    return time.time()

def agent_respond():
    """Service Agent processes request and responds after simulated network delay."""
    # Simulación de latencia variable (para probar diferentes escenarios)
    simulated_delay = random.uniform(0.05, 1.5)  # 50 ms a 1500 ms
    time.sleep(simulated_delay)
    print("Service Agent: Response delivered.")
    return time.time()

# Simulación de múltiples interacciones para observar comportamiento
print("=== Iniciando simulación de interacciones agent-to-agent ===")

for attempt in range(1, 8):  # 7 intentos para ver cómo evoluciona el streak
    print(f"\n[Interacción {attempt}]")
    
    start_time = agent_request()
    end_time = agent_respond()
    
    latency_ms = (end_time - start_time) * 1000
    print(f"Measured round-trip latency: {latency_ms:.0f} ms")
    
    threshold_ms = 300
    
    if latency_ms < threshold_ms:
        print("✅ Latency safe — immediate x402 payment executed.")
        high_latency_streak = 0  # Reset streak
    else:
        iou_amount_usd = 0.05
        print(f"⚠️ Latency exceeded threshold — x402 payment deferred.")
        print(f"   Service delivered. IOU issued for {iou_amount_usd} USD.")
        print("   Settlement pending until latency returns below threshold.")
        
        high_latency_streak += 1
        print(f"Consecutive high-latency incidents: {high_latency_streak}/{SECURITY_UPGRADE_TRIGGER}")
        
        if high_latency_streak >= SECURITY_UPGRADE_TRIGGER:
            print("🚨 Elevated risk detected — autonomously acquiring additional security layer.")
            current_security_level += 1
            new_module = f"Security Layer {current_security_level} (enhanced encryption & anomaly detection)"
            security_modules.append(new_module)
            print(f"   Activated: {new_module}")
            print(f"   Current security level: {current_security_level}")
            print(f"   Active modules: {', '.join(security_modules)}")
            high_latency_streak = 0  # Reset tras upgrade

    time.sleep(1.2)  # Pausa entre interacciones para legibilidad

print("\n=== Simulación finalizada ===")
print(f"Security level alcanzado: {current_security_level}")
print(f"Módulos de seguridad activos: {security_modules}")
Added autonomous security upgrade logic for repeated risk
