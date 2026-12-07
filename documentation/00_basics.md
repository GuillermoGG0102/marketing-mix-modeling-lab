# Python y R desde cero: primera sesión
Instala Python 3.10+ y R desde python.org y cran.r-project.org. Abre una terminal en la raíz del repositorio. Ejecuta python -m venv .venv; activa el entorno con .venv\Scripts\activate en Windows o source .venv/bin/activate en Linux/macOS. Ejecuta python -m pip install -r requirements.txt y python data_generator/generate.py. Rscript debe estar en PATH.
## Conceptos
Una variable guarda un valor; una lista o vector agrupa valores; una función recibe argumentos y devuelve resultados. Un dataframe es una tabla con columnas tipadas. Python usa índices desde cero; R desde uno. En Python d.head() llama a un método; en R head(d) llama a una función. groupby y aggregate resumen por grupos. axis=1 y rowSums suman columnas por fila. Los valores ausentes no equivalen a cero.
## Práctica
Ejecuta python python/00_basics.py y Rscript R/00_basics.R. Identifica filas, columnas y tipos. El ratio ingresos/gasto observado no es ROAS incremental porque incluye baseline y otros efectos.
Lecturas: https://docs.python.org/3/tutorial/ ; https://r4ds.hadley.nz/ ; https://pandas.pydata.org/docs/getting_started/intro_tutorials/
