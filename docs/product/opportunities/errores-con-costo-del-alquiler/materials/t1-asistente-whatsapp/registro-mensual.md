# Registro mensual por unidad

Una fila por unidad y por mes, desde la primera alta del nivel 1. Alimenta los niveles 2, 3 y 4 del [plan de exposición](../../../../features/asistente-whatsapp/exposure-plan.md). El archivo es [registro-mensual.csv](registro-mensual.csv) (se abre en Google Sheets o Excel).

La [planilla de T1](planilla-registro.md) sigue aparte: ahí van la oferta, el primer pago y los minutos del alta. Los minutos del alta no se repiten acá.

**Datos personales:** no lleva nombres, teléfonos, direcciones ni datos del inquilino. Los textos se copian sin nombres propios. La relación entre código y contacto se guarda aparte, fuera del repo.

## Cuándo se completa
- **Al dar de alta una unidad:** se crea la fila del mes 1.
- **Cada vez que se trabaja para un dueño:** se suman los minutos en el momento, no a fin de mes. Si la tarea cubre varias unidades, se divide en partes iguales.
- **Después de cada fecha de aumento:** se pregunta si lo aplicó y con qué monto.
- **Al empezar cada mes:** se crea la fila nueva y se anota si renovó. Si no renueva en 7 días, la fila queda con `pago_servicio = no`, se completa la baja y no se crean más filas.
- **Mes 4:** se usa solo para anotar la renovación. Sus aumentos y minutos no entran en las cuentas de abajo.

## Columnas

| Columna | Qué va | Valores |
|---|---|---|
| `id_dueno` | El mismo código de la planilla de T1 | D01, D02… |
| `id_unidad` | Código de la unidad, sin dirección | D01-U1, D01-U2… |
| `red_personal` | Se copia de la planilla de T1 | sí · no |
| `mes` | Mes del servicio para ese dueño, contado desde su alta | 1 · 2 · 3 · 4 |
| `periodo_desde` | Primer día de ese mes. En el mes 1 es la fecha de alta: el día en que el dueño confirma el resumen. Si no lo confirma en 72 horas (`resultado_resumen = no-confirmó` en la planilla de T1), es la fecha del pago, y no se cambia aunque confirme después | fecha |
| `pago_servicio` | Pagó el servicio de esa unidad para ese mes, hasta 7 días después de `periodo_desde`. En el mes 1 es el pago de T1 | sí · no |
| `fecha_pago_servicio` | Cuándo entró ese pago | fecha · — |
| `aumento_previo` | Solo en el mes 1: si el último aumento anterior al servicio se aplicó en fecha. Se pregunta después del pago | en-fecha · tarde · no-sabe · no-hubo |
| `fecha_aumento` | Fecha de aumento del contrato, si cae en este mes | fecha · — |
| `fecha_aviso` | Día en que se mandó el aviso **con el monto calculado**. Avisar que falta el índice no cuenta | fecha · — |
| `aviso_a_tiempo` | El aviso con el monto salió antes de `fecha_aumento` | sí · no · — |
| `motivo_aviso_tarde` | Si no salió a tiempo, por qué | índice-sin-publicar · demora-propia · — |
| `aumento_aplicado` | Qué hizo el dueño. `en-fecha`: pidió el monto nuevo completo desde el período que correspondía | en-fecha · tarde · monto-menor · no-aplicado · sin-confirmar · — |
| `motivo_aumento` | Si no fue `en-fecha`, lo que dijo, tal cual | texto |
| `pago_alquiler` | Lo que respondió el dueño sobre el pago del inquilino. Si no responde, `sin-confirmar` | paga · impaga · sin-confirmar |
| `min_avisos` | Minutos de buscar el índice, calcular y mandar el aviso | número |
| `min_pagos` | Minutos de la pregunta mensual, el estado de los pagos y el cobro del servicio | número |
| `min_consultas` | Minutos de responder preguntas del dueño | número |
| `min_correcciones` | Minutos de arreglar errores propios o datos mal cargados | número |
| `fecha_baja` | Día en que la unidad dejó el servicio | fecha · — |
| `tipo_baja` | Por qué dejó el servicio | fin-del-alquiler · decisión-del-dueño · no-renovó · — |
| `motivo_baja` | Lo que dijo el dueño, tal cual | texto |
| `notas` | Cualquier otra cosa | texto |

## Cómo se lee
Se lee cuando el último dueño del grupo cumple sus 3 meses y los 7 días para renovar. Cada cuenta se repite solo con `red_personal = no`.

### Nivel 2 · creencia 10
Se usan los meses 1 a 3.
- **Base:** filas con `fecha_aumento` y `aviso_a_tiempo = sí`.
- **Señal:** filas de la base con `aumento_aplicado = en-fecha` / base. Las `sin-confirmar` quedan en la base y no suman.
- **Mínimo:** 15 aumentos en la base, de al menos 8 dueños.
- **Avanza** con 70% o más · **Frena** con 50% o menos · Zona media entre los dos.
- **Control:** si más del 20% de las filas con `fecha_aumento` tiene `aviso_a_tiempo = no`, el resultado es `inconclusive`. `motivo_aviso_tarde` dice si fue por el índice o por demora propia.
- **Solo para leer:** comparar con `aumento_previo`, para ver si ya los aplicaban en fecha antes del servicio.

### Nivel 3 · creencia 11
- **Base:** unidades con `pago_servicio = sí` en el mes 1.
- **Señal:** unidades con `pago_servicio = sí` en los meses 1, 2, 3 y 4 / base. Las bajas por `fin-del-alquiler` cuentan como perdidas y se informan aparte.
- **Mínimo:** 20 unidades en la base, de al menos 10 dueños.
- **Avanza** con 70% o más · **Frena** con 50% o menos · Zona media entre los dos.

### Nivel 4 · creencia 12
Se usan los meses 1 a 3.
- **Señal:** suma de `min_avisos`, `min_pagos`, `min_consultas` y `min_correcciones` de todas las filas / cantidad de filas con `pago_servicio = sí`.
- **Mínimo:** 20 unidades al inicio.
- **Avanza** con menos de 20 minutos · **Frena** con 20 o más.
- **Si frena:** la columna de minutos con la suma más alta es la tarea a automatizar.

## Si un dueño pide borrar sus datos
Se borran sus filas, incluidos los textos. Antes se suman a los totales del grupo, sin código ni textos: unidades que entraron y renovaron, aumentos avisados y aplicados, y minutos. Así la baja no desaparece del resultado y no queda nada que identifique al dueño.
