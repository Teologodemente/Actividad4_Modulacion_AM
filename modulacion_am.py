
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# ACTIVIDAD FORMATIVA 4
# IMPLEMENTACIÓN DE UN SISTEMA DE MODULACIÓN AM
# ==========================================

# 1. Parámetros de la simulación
frecuencia_mensaje = 5       # Frecuencia de la señal de información (Hz)
frecuencia_portadora = 100   # Frecuencia de la portadora (Hz)
amplitud_mensaje = 1         # Amplitud del mensaje
amplitud_portadora = 2       # Amplitud de la portadora
indice_modulacion = 0.7      # Índice de modulación

# Tiempo de simulación
frecuencia_muestreo = 5000
duracion = 1
t = np.linspace(0, duracion, int(frecuencia_muestreo * duracion),
                endpoint=False)

# 2. Generación de la señal de información
mensaje = amplitud_mensaje * np.cos(2 * np.pi * frecuencia_mensaje * t)

# 3. Generación de la señal portadora
portadora = amplitud_portadora * np.cos(
    2 * np.pi * frecuencia_portadora * t
)

# 4. Implementación de la modulación AM
senal_am = amplitud_portadora * (
    1 + indice_modulacion * mensaje
) * np.cos(2 * np.pi * frecuencia_portadora * t)

# 5. Gráficas iniciales
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(t, mensaje)
plt.title("Señal de información")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(t, portadora)
plt.title("Señal portadora")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(t, senal_am)
plt.title("Señal modulada en amplitud (AM)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()

plt.tight_layout()
plt.savefig("01_senales_iniciales.png", dpi=300)
plt.show()
# 6. Análisis de frecuencia mediante FFT

N = len(senal_am)

frecuencias = np.fft.fftfreq(N, 1 / frecuencia_muestreo)
espectro = np.abs(np.fft.fft(senal_am)) / N

# Mostrar únicamente las frecuencias positivas
mascara = frecuencias >= 0

plt.figure(figsize=(12, 5))
plt.plot(frecuencias[mascara], espectro[mascara])

plt.title("Espectro de frecuencia de la señal AM")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Amplitud")
plt.xlim(0, 150)
plt.grid()

plt.tight_layout()
plt.savefig("02_espectro_frecuencia.png", dpi=300)
plt.show()
# 7. Análisis de ruido en la señal AM

np.random.seed(42)

nivel_ruido = 0.5
ruido = nivel_ruido * np.random.normal(0, 1, len(senal_am))

senal_con_ruido = senal_am + ruido

plt.figure(figsize=(12, 5))

plt.plot(t[:500], senal_am[:500], label="Señal AM original")
plt.plot(t[:500], senal_con_ruido[:500],
         label="Señal AM con ruido", alpha=0.7)

plt.title("Comparación de señal AM con ruido")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("03_senal_con_ruido.png", dpi=300)
plt.show()
# 8. Análisis de distorsión en la señal AM

senal_distorsionada = senal_am + 0.25 * (senal_am ** 3)

plt.figure(figsize=(12, 5))

plt.plot(t[:500], senal_am[:500], label="Señal AM original")
plt.plot(t[:500], senal_distorsionada[:500],
         label="Señal distorsionada", alpha=0.8)

plt.title("Comparación de señal AM con distorsión")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("04_senal_distorsion.png", dpi=300)
plt.show()
# 9. Análisis de atenuación en la señal AM

factor_atenuacion = 0.4

senal_atenuada = factor_atenuacion * senal_am

plt.figure(figsize=(12, 5))

plt.plot(t[:500], senal_am[:500], label="Señal AM original")
plt.plot(t[:500], senal_atenuada[:500],
         label="Señal AM atenuada")

plt.title("Comparación de señal AM con atenuación")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("05_senal_atenuacion.png", dpi=300)
plt.show()
# 10. Comparación general de los escenarios de comunicación

plt.figure(figsize=(14, 10))

plt.subplot(4, 1, 1)
plt.plot(t[:500], senal_am[:500])
plt.title("Señal AM original")
plt.grid()

plt.subplot(4, 1, 2)
plt.plot(t[:500], senal_con_ruido[:500])
plt.title("Señal AM con ruido")
plt.grid()

plt.subplot(4, 1, 3)
plt.plot(t[:500], senal_distorsionada[:500])
plt.title("Señal AM con distorsión")
plt.grid()

plt.subplot(4, 1, 4)
plt.plot(t[:500], senal_atenuada[:500])
plt.title("Señal AM con atenuación")
plt.xlabel("Tiempo (s)")
plt.grid()

plt.tight_layout()
plt.savefig("06_comparacion_general.png", dpi=300)
plt.show()