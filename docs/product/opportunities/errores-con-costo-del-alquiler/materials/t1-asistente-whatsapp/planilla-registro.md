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
| `fecha_limite` | `fecha_oferta` + 7 días corridos | fecha |
| `respondio` | Contestó la oferta, lo que sea | sí · no |
| `fecha_respuesta` | Primera respuesta a la oferta | fecha |
| `recordatorio_fecha` | Si se mandó el recordatorio (día 3 o 4) | fecha · — |
| `mando_contratos` | Mandó fotos de algún contrato dentro del plazo | sí · no |
| `unidades_con_contrato` | De cuántas unidades | número |
| `con_datos_inquilino` | Los contratos que mandó están completos, con los datos del inquilino | todos · algunos · ninguno |
| `fecha_contratos` | Cuándo los mandó | fecha |
| `pago` | Pagó el primer mes dentro del plazo | sí · no |
| `unidades_pagas` | Cuántas unidades pagó | número |
| `monto_pagado` | Total transferido | $ |
| `fecha_pago` | Cuándo entró el pago | fecha |
| `cuenta_para_umbral` | **Al menos un contrato completo con datos del inquilino y el primer mes de esa unidad pagado, las dos cosas antes de `fecha_limite`.** Una promesa ("la semana que viene") no cuenta. | sí · no |
| `paso_corte` | Dónde se cortó | no-respondió · respondió-sin-interés · interés-sin-contratos · contratos-sin-pago · completó |
| `motivo_textual` | Lo que dijo para cortarse, tal cual | texto |
| `minutos_alta_por_unidad` | Solo si completó: minutos que llevó dar de alta cada unidad | número |
| `notas` | Cualquier otra cosa | texto |

## Cómo se lee (al cerrar la ronda)

La ronda cierra cuando el último dueño cumple sus 7 días.

- **n** = filas (dueños que recibieron la oferta). Con n < 10 el resultado es `inconclusive` y se sigue reclutando.
- **Señal** = filas con `cuenta_para_umbral = sí` / **n**. Sobre todos los que recibieron la oferta, no sobre los que respondieron.
  - Pasa: 30% o más · Falla: 10% o menos · Zona media: entre los dos.
- **Sin la red personal:** la misma cuenta solo con `red_personal = no`. Si pasa con todos pero no sin la red, el resultado es `inconclusive`.
- **En zona media:** contar `paso_corte`. El paso con más dueños elige la variante de T2 (regla de decisión del diseño).
- **Solo para leer, sin umbral:** unidades pagas por dueño (`unidades_pagas`), cuántos conocían una alternativa gratis, y los minutos de alta por unidad.
- **Procedencia:** todos los dueños son `real`. Ensayos con compañeros o con la persona sintética no van en esta planilla.
