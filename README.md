
# Sistema de Modulación en Amplitud (AM)

## Actividad formativa 4

### Descripción del proyecto

Este proyecto implementa un sistema de modulación en amplitud (AM) utilizando Python. Su propósito es analizar el comportamiento de una señal modulada y evaluar los efectos que producen el ruido, la distorsión y la atenuación durante una transmisión.

## Herramientas utilizadas

- Python 3
- NumPy
- SciPy
- Matplotlib
- Visual Studio Code

## Desarrollo

El programa realiza las siguientes operaciones:

1. Generación de una señal de información.
2. Generación de una señal portadora.
3. Implementación de la modulación AM.
4. Análisis de la señal en el dominio del tiempo.
5. Análisis del espectro de frecuencia mediante FFT.
6. Simulación de ruido en la señal.
7. Simulación de distorsión.
8. Simulación de atenuación.
9. Comparación de los diferentes escenarios.

## Evidencias gráficas

| Archivo | Descripción |
|---|---|
| 01_senales_iniciales.png | Señales de información, portadora y AM |
| 02_espectro_frecuencia.png | Espectro de frecuencia |
| 03_senal_con_ruido.png | Señal afectada por ruido |
| 04_senal_distorsion.png | Señal distorsionada |
| 05_senal_atenuacion.png | Señal atenuada |
| 06_comparacion_general.png | Comparación de escenarios |

## Instalación

Instalar las dependencias con:

```bash
pip install -r requirements.txt
```

## Ejecución

Ejecutar el programa con:

```bash
python3 modulacion_am.py
```

## Conclusión

La simulación permite observar cómo funciona la modulación en amplitud y cómo diferentes condiciones de transmisión afectan la señal. El ruido introduce variaciones no deseadas, la distorsión modifica su forma y la atenuación reduce su amplitud.

El análisis permite comprender la importancia de mantener una buena calidad de transmisión para recuperar correctamente la información enviada.
