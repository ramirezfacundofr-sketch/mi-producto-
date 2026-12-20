---
created: 2026-12-20 11:32
spec: docs/product/features/asistente-whatsapp/spec.md
exposure-plan: docs/product/features/asistente-whatsapp/exposure-plan.md
level: 1 · Oferta y alta pagas (creencia 9)
status: designed
---

# Métricas de: Asistente de alquileres por WhatsApp · nivel 1

> Decide una sola métrica: `activation`, que es la señal de T1. Las demás la explican y no hacen avanzar ni frenar el nivel. Ningún objetivo sale de datos reales: no hay.

Las columnas citadas están en la [planilla de T1](../../opportunities/errores-con-costo-del-alquiler/materials/t1-asistente-whatsapp/planilla-registro.md), salvo las de retención, que están en el [registro mensual](../../opportunities/errores-con-costo-del-alquiler/materials/t1-asistente-whatsapp/registro-mensual.md). No hay software: todo se anota a mano.

## Target audience
Dueños reales con 2 a 5 unidades en Argentina, que administran solos, dieron permiso y **recibieron la oferta**. Mínimo 10; con menos, el resultado es `inconclusive`.
- **Denominador de todo:** n = filas de la planilla, hayan respondido o no.
- **Doble lectura:** cada métrica se informa con todos y solo con `red_personal = no`, siempre con los números absolutos (por ejemplo, 3 de 10).
- **Si alguien pide borrar sus datos:** antes de borrar la fila se suma a los totales, sin código ni textos. Sigue contando en n.
- El inquilino no cuenta: no usa el servicio.

## Expected frequency
- **Alta:** una vez por dueño. Es lo único que se observa en 7 días.
- **Uso posterior:** mensual, por el control de pagos y el cobro. `assumption`: sale del diseño del servicio, no de dueños reales.
- **Aumentos:** según el contrato; 46% de ajuste trimestral en el AMBA (`secondary`, [research](../../evidence/research/2026-12-07-2048-errores-con-costo-del-alquiler.md)).

## Acquisition
- **Signal:** el dueño empieza el alta: manda algún dato de ajuste o paga.
- **Expanded definition:** al menos una unidad, con datos completos o no, hasta el día límite inclusive. Contestar o mostrar interés no alcanza.
- **Calculation:** filas con `mando_datos = sí` o `pago = sí` / n, en 7 días por dueño
- **Target:** 50% · **Why:** `assumption`. Para llegar al 30% de activation, deja margen para perder hasta 2 de cada 5 dueños entre empezar y completar.
- **Events needed:** `fecha_oferta`, `fecha_limite`, `mando_datos`, `fecha_datos`, `pago`, `fecha_pago`, `red_personal`
- **Antes de este paso:** se informa también `respondio = sí` / n, sin objetivo.

## Activation (métrica principal, la que decide)
- **Signal:** manda los datos completos de al menos una unidad y paga el primer mes de **esa** unidad.
- **Expanded definition:** cláusula, fecha y monto actual, más el pago recibido, todo hasta el día límite inclusive.
- **Signal threshold:** datos completos y pago, los dos · **Why:** es el compromiso que nombran la hipótesis y la creencia 9 · **Excludes:** datos sin pago, pago sin datos completos, promesas, y lo que llega fuera de plazo.
- **Calculation:** filas con `cuenta_para_umbral = sí` / n, en 7 días por dueño
- **Target:** 30% o más, también sin la red personal · **Why:** es el umbral de T1.
- **Events needed:** `cuenta_para_umbral`, `unidades_completas_y_pagas`, `datos_completos`, `fecha_datos`, `pago`, `fecha_pago`, `fecha_limite`, `red_personal`
- **Control:** `cuenta_para_umbral = sí` solo si `unidades_completas_y_pagas` es 1 o más.
- **Límite:** mide compromiso, no valor recibido. Según la spec, el valor llega cuando el dueño aplica el aumento en fecha (nivel 2).

## Retention
- **Signal:** `not computable` en este nivel. La primera renovación es al mes y el nivel dura 7 días.
- **Expanded definition:** no se reemplaza por otra señal. Pagar varias unidades muestra tamaño de la compra, no recurrencia.
- **Retention curve:** la cohorte se arma ahora y se lee en el nivel 3: dueños y unidades por mes de alta, con `periodo_desde` del mes 1.
- **Calculation:** ninguna
- **Target:** ninguno · **Why:** el 70% a los 3 meses es del nivel 3.
- **Events needed:** en `registro-mensual.csv`, la fila del mes 1 de cada unidad: `id_dueno`, `id_unidad`, `red_personal`, `mes`, `periodo_desde`, `pago_servicio`, `fecha_pago_servicio`

## Satisfaction (aproximación observable, no encuesta)
- **Instrument:** respuesta al resumen del alta (mensaje 4) · **Question:** ninguna de opinión; se pide confirmar o corregir los datos · **When it shows:** hasta 24 horas después de completar datos y pago · **Cut:** confirma todas sus unidades sin corregir nada.
- **Expanded definition:** tiene 72 horas para confirmar desde el resumen. Si corrige una unidad, no cuenta, y se anota si el error fue nuestro o del dato enviado. El silencio es `no-confirmó`, nunca conformidad.
- **Calculation:** filas con `cuenta_para_umbral = sí` y `resultado_resumen = sin-correcciones` / n. Aparte: la misma cuenta sobre los que activaron, y cuántos respondieron el resumen.
- **Target:** 20% · **Why:** `assumption`. Son 2 de cada 3 dueños que activan, si activation llega justo al 30%.
- **Events needed:** `cuenta_para_umbral`, `fecha_resumen`, `resultado_resumen`
- **Plazo:** puede cerrar hasta 4 días después que la ronda. No demora la decisión.
- **Límite:** se eligió no preguntar opiniones. Confirmar muestra que el alta salió bien, no que el dueño esté conforme, y también depende de que transcribamos bien.
- **Quienes se cortan:** se leen `motivo_textual` y `motivo_codigo`, en cantidades y sin objetivo. El código se asigna al cerrar la ronda. Quien no dijo nada es `sin-motivo`; no se le inventa uno.

## Embudo
| Paso | Cálculo | Si la caída está acá |
|---|---|---|
| Recibió → respondió | `respondio = sí` / n | Mensaje, canal o interés |
| Respondió → empezó el alta | empezaron / respondieron | Interés, confianza o esfuerzo |
| Empezó → activó | activaron / empezaron | Precio o datos incompletos |
| Activó → confirmó sin corregir | confirmaron / activaron | Calidad del alta |

Son pistas, no causas: se contrastan con `paso_corte` y `motivo_textual`. Con unos 10 dueños, cada uno mueve 10 puntos.

## Business metrics
- **Declarada en el [overview](../../overview.md):** unidades pagas activas a los 3 meses. No se puede leer en este nivel. Se informa `unidades_pagas`, total y por dueño, como punto de partida y sin objetivo.
- **Creencias [viability]:** la 11 se lee en el nivel 3. La 4 (precio, `weakened`) no se resuelve acá: se prueba un solo precio.

## Exposure plan reconciliation
| Criterio del nivel 1 | Qué lo lee |
|---|---|
| Al menos 10 dueños | n. Con menos, `inconclusive` |
| Avanza con 30% o más, también sin la red | `activation`, total y con `red_personal = no` |
| Pasa solo gracias a la red | `activation` en las dos lecturas: `inconclusive` |
| Frena con 10% o menos | `activation` sobre el total; sin la red se informa al lado |
| Entre los dos, se cambia una variable | `activation` da la zona; `paso_corte` elige qué cambiar |

Ningún objetivo contradice el plan. `acquisition` y `satisfaction` por debajo del objetivo no frenan el nivel, y por encima no lo hacen avanzar.
