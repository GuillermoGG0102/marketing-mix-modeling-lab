# Causalidad, experimentación e incrementalidad
## Conceptos
El efecto causal compara Y(1) y Y(0), resultados potenciales bajo tratamiento y ausencia de tratamiento. Solo observamos uno por unidad. La aleatorización permite estimar efectos promedio. Un DAG representa supuestos: demanda -> gasto y demanda -> ventas; gasto -> ventas. Controlar demanda puede bloquear confusión; controlar clics (mediador) puede eliminar parte del efecto total. No controles variables automáticamente por correlación.
## Laboratorio
Ejecuta python data_generator/generate_experiments.py, python python/05_experiment.py y Rscript R/05_experiment.R. Hay 30 pares de mercados ficticios, uno tratado al azar por par, 5000 euros adicionales por tratado y un efecto verdadero de 2.4 euros por euro. El estimador es la media de (post-pre) tratado menos (post-pre) control por par. El intervalo t usa los 30 pares como unidades independientes. Supone ausencia de interferencia, asignación respetada y pares independientes. No representa una prueba real de plataformas.
## Calibración MMM
Un experimento informa el efecto incremental de un canal para un periodo, población y contraste de gasto concretos. No impongas su iROAS como constante global. Compara el contrafactual del MMM con el mismo contraste y usa incertidumbre experimental en la calibración. Evita reutilizar el mismo experimento como validación independiente.
Referencias: https://mixtape.scunning.com/ ; https://developers.google.com/meridian/docs/advanced-modeling/roi-priors-and-calibration
