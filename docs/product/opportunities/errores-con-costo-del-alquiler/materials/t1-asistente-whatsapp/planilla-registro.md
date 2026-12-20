# T1 · Planilla de registro por dueño

Una fila por dueño que recibe la oferta. La planilla es [planilla-registro.csv](planilla-registro.csv) (se abre en Google Sheets o Excel).

**Datos personales:** la planilla no lleva nombre ni teléfono, solo un `id` (D01, D02…). La relación id ↔ contacto se guarda aparte, fuera del repo, y se borra con los contactos al cerrar T1 (salvo los que siguen con el servicio). Los textos de `motivo_textual` y `alt_gratis_textual` se copian sin nombres propios.

## Columnas

| Columna | Qué va | Valores |
|---|---|---|
| `id` | Código del dueño | D01, D02… |
| `canal` | De dónde vino | encuesta-R4 · entrevista · grupo-fb · zonaprop · argenprop · mercadolibre · otro |
| `red_personal` | Lo conocemos de antes (amigo, familiar, conocido) | sí · no |
| `permiso_oferta` | Cómo dio el permiso para recibir la oferta | R4 · cierre-entrevista · contacto-directo |
| `screening_ok` | Es del segmento: 2 a 5 unidades propias, administra solo (en todas o algunas), no es **borde** ni trabaja en el rubro | sí · no (si es no, no recibe la oferta y no va en la planilla) |
| `fecha_entrevista` | Si tuvo entrevista; la oferta va siempre después | fecha · — |
| `unidades_tiene` | Unidades alquiladas hoy | 2 a 5 |
| `conoce_alt_gratis` | Respuesta al mensaje 0 | sí · no · no-contestó |
| `alt_gratis_textual` | Qué nombró, tal cual | texto |
| `alquiler_usado_para_precio` | El alquiler con el que se calculó el monto en pesos | $ · ejemplo-600000 |
| `fecha_oferta` | Día en que se mandó la oferta (mensaje 1) | fecha |
| `fecha_limite` | `fecha_oferta` + 7 días corridos. Ese día cuenta completo | fecha |
| `respondio` | Contestó la oferta, lo que sea | sí · no |
| `fecha_respuesta` | Primera respuesta a la oferta | fecha |
| `recordatorio_fecha` | Si se mandó el recordatorio (día 3 o 4) | fecha · — |
| `mando_datos` | Mandó datos de ajuste de alguna unidad dentro del plazo | sí · no |
| `unidades_con_datos` | De cuántas unidades | número |
| `datos_completos` | De las unidades que mandó, cuántas traen cláusula, fecha y monto actual | todos · algunos · ninguno |
| `fecha_datos` | Cuándo los mandó | fecha |
| `pago` | Pagó el primer mes dentro del plazo | sí · no |
| `unidades_pagas` | Cuántas unidades pagó | número |
| `unidades_completas_y_pagas` | Cuántas unidades tienen los tres datos **y** el primer mes pagado, hasta `fecha_limite` inclusive | número |
| `monto_pagado` | Total transferido | $ |
| `fecha_pago` | Cuándo entró el pago | fecha |
| `cuenta_para_umbral` | **Al menos una unidad con cláusula, fecha y monto actual, y el primer mes de esa unidad pagado, las dos cosas hasta `fecha_limite` inclusive.** Es sí solo si `unidades_completas_y_pagas` es 1 o más. Una promesa ("la semana que viene") no cuenta. | sí · no |
| `paso_corte` | Dónde estaba al cerrar el día límite. `datos-incompletos`: mandó algo, sin completar ninguna unidad, y no pagó. `datos-sin-pago`: completó al menos una unidad y no pagó. `pago-sin-datos-completos`: pagó, pero ninguna unidad paga tiene los tres datos | no-respondió · respondió-sin-interés · interés-sin-datos · datos-incompletos · datos-sin-pago · pago-sin-datos-completos · completó |
| `motivo_textual` | Lo que dijo para cortarse, tal cual | texto |
| `motivo_codigo` | Agrupa `motivo_textual` al cerrar la ronda, sin reemplazarlo. Si no dijo nada, `sin-motivo`. Si completó, — | precio · confianza-datos · lo-hago-solo · alternativa-gratis · no-lo-necesito · esfuerzo · otro · sin-motivo · — |
| `fecha_resumen` | Solo si completó: día en que se mandó el resumen del alta (mensaje 4) | fecha · — |
| `resultado_resumen` | Solo si completó: qué contestó en las 72 horas siguientes. Con varias unidades, una corrección alcanza para no ser `sin-correcciones`; si hubo de los dos tipos, va `error-nuestro` | sin-correcciones · error-nuestro · dato-del-dueño · no-confirmó · — |
| `minutos_alta_por_unidad` | Solo si completó: minutos que llevó dar de alta cada unidad | número |
| `notas` | Cualquier otra cosa | texto |

## Cómo se lee (al cerrar la ronda)

La ronda cierra cuando el último dueño cumple sus 7 días.

- **n** = filas (dueños que recibieron la oferta). Con n < 10 el resultado es `inconclusive` y se sigue reclutando.
- **Señal** = filas con `cuenta_para_umbral = sí` / **n**. Sobre todos los que recibieron la oferta, no sobre los que respondieron.
  - Pasa: 30% o más · Falla: 10% o menos · Zona media: entre los dos.
- **Sin la red personal:** la misma cuenta solo con `red_personal = no`. Si pasa con todos pero no sin la red, el resultado es `inconclusive`.
- **En zona media:** contar `paso_corte`, sumando `interés-sin-datos`, `datos-incompletos` y `pago-sin-datos-completos` como un solo grupo ("no mandaron los datos"). El grupo con más dueños elige la variante de T2 (regla de decisión del diseño).
- **Solo para leer, sin umbral:** unidades pagas por dueño (`unidades_pagas`), cuántos conocían una alternativa gratis, y los minutos de alta por unidad.
- **Métricas del nivel 1:** las definiciones y los objetivos están en [metrics.md](../../../../features/asistente-whatsapp/metrics.md). Solo decide la señal de arriba.
- **Si un dueño pide borrar sus datos:** antes de borrar su fila se suma a los totales de la ronda, sin código ni textos. Sigue contando en **n**.
- **Procedencia:** todos los dueños son `real`. Ensayos con compañeros o con la persona sintética no van en esta planilla.
