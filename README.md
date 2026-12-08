# Marketing Mix Modeling Lab

## Laboratorios de la edición final del libro

El material de práctica del libro está en [edicion-final/](edicion-final/). Incluye el caso central en Python y R, los ejemplos por capítulo, los ejercicios de programación, los adaptadores avanzados y las salidas de referencia. Los archivos proceden del ZIP adjunto a la edición A4 de 190 páginas.

### Ejecutar el caso central

Descarga el repositorio o clónalo. En una terminal, entra en `edicion-final/`.

```bash
python -m venv .venv
```

Activa el entorno con `source .venv/bin/activate` en macOS o Linux, o con `.\.venv\Scripts\Activate.ps1` en PowerShell. Después:

```bash
python -m pip install -r requirements.txt
python laboratorio.py
python graficos.py
```

Para el caso equivalente en R, instala R y ejecuta desde la misma carpeta:

```bash
Rscript laboratorio.R
```

El caso central en R usa solo R base. En Python y R, el resultado de referencia para Madrid es un MAE de test de **3.370,65 EUR**, frente a **10.189,00 EUR** de la referencia estacional. Consulta [las salidas de Python](edicion-final/salida_principal.txt) y [de R](edicion-final/salida_R_Nativo.txt).

### Datos

Todos los datos son sintéticos. El [panel semanal](edicion-final/datasets/mmm_weekly.csv) contiene 832 filas (208 semanas y cuatro regiones). Las [fuentes simuladas](edicion-final/datasets/raw/) incluyen ventas, calendario, precios y gasto por canal. Las carpetas `advanced/` y `ground_truth/` se usan para prácticas avanzadas y comprobaciones. Reserva la verdad sintética para evaluar los resultados después del ajuste.

### Rutas de aprendizaje y adaptadores

- [Programación](edicion-final/programacion/) contiene seis fichas por lenguaje. Abre esa carpeta como directorio de trabajo para reproducir los ejercicios del capítulo 3.
- [Código por capítulo](edicion-final/codigo/) incluye ejemplos y los adaptadores de Meridian, PyMC-Marketing y Robyn. Sigue las instrucciones y versiones de [LEEME.txt](edicion-final/LEEME.txt) e instala cada framework en su propio entorno.

## Práctica inicial del repositorio

La introducción original sigue disponible. Desde la raíz, ejecuta `python data_generator/generate.py` (Python 3.10+), instala `pip install -r requirements.txt`, ejecuta `python python/01_model.py` o `Rscript R/01_model.R` y continúa con [el ejercicio 01](exercises/01.md).
