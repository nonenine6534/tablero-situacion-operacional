# Tablero de situación operacional

Resume el estado de las unidades y las alertas de un ejercicio simulado en
un solo nivel general: normal, atención o crítico.

## Problema que resuelve

Mirar listas sueltas no dice si la situación es grave. El tablero calcula el
porcentaje de unidades disponibles (operativas o en tarea) y eleva el nivel
si hay alertas críticas/alta sin atender o si menos de la mitad de las
unidades están disponibles. Atender una alerta actualiza el nivel al momento.

## Cómo ejecutar

```bash
python3 main.py
python3 test_main.py
```

Sin dependencias. Estados y severidades se validan contra listas cerradas.

## Ejemplo

Cuatro unidades (una fuera de servicio: 75 % disponibles) y una alerta
crítica sin atender dan nivel `critico`; al atenderla, baja a `atencion`
porque queda una alerta alta.

## Nota

Proyecto de práctica de Carlos Destrades (nonenine6534), serie de 70 repos.
Ejercicio simulado con datos inventados.
