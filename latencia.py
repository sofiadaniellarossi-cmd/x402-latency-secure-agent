import time
import random

def medir_latencia():
    # Simulamos una latencia real (en segundos)
    return random.uniform(0.1, 2.0)

# Ejemplo de uso
latencia_actual = medir_latencia()
print(f"Latencia medida: {latencia_actual:.3f} segundos")

if latencia_actual < 0.3:
    print("La red está rápida → ejecutar el pago")
else:
    print("La red está lenta → esperar y no pagar todavía")
  Primer heartbeat para medir latencia
