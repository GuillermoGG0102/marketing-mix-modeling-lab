# Capítulo práctico: ingeniería de datos

La unidad de observación es región-semana. Agrega cada fuente a esa granularidad antes de unirla. Una unión muchos-a-muchos multiplica ingresos e inversión y altera el ROI. Un outer join permite detectar semanas ausentes; no las oculta como un inner join.

## Ejecución desde la raíz

```sh
python data_generator/generate.py
python data_generator/generate_sources.py
pip install -r requirements.txt
python python/02_etl.py
Rscript R/02_etl.R
```

En Python, merge(validate='one_to_one') comprueba cardinalidad; indicator muestra coincidencias. En R, anyDuplicated valida la clave antes de merge. Las aserciones detienen el pipeline si falla un contrato de datos. El calendario de este ejercicio se repite por región deliberadamente. Las fuentes son desgloses del panel sintético, no extracciones reales de plataformas.

Referencias: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html y https://stat.ethz.ch/R-manual/R-devel/library/base/html/merge.html
