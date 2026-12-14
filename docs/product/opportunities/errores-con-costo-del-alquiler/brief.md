---
created: 2026-12-07 20:26
status: framed
segment: propietarios con 2 a 5 unidades en Argentina que administran solos sus alquileres tradicionales, sin inmobiliaria
personas: adriana-molina, florencia-ledesma, diego-acosta, hector-ledesma, patricio-echeverria
---

# Oportunidad: errores con costo por perder el control del alquiler

Los propietarios con 2 a 5 departamentos en Argentina que administran solos sus alquileres pierden plata y tiempo (aumentos tarde o mal calculados, meses sin saber si está pago, servicios impagos al final del contrato, discusiones por el monto) porque la relación con cada inquilino está repartida entre WhatsApp, mail, transferencias y Excel; y desde el DNU 70/2023 cada contrato puede pactar su propio índice y frecuencia de ajuste, lo que multiplica las fórmulas que un mismo dueño tiene que seguir.

## El problema

Oportunidad paraguas con cuatro sub-problemas, medidos con la definición de *error con costo* del overview:

1. Aumentos aplicados tarde o mal calculados.
2. Meses sin poder confirmar si está pago.
3. Servicios o expensas impagos al final del contrato.
4. Discusiones con el inquilino por el monto.

Cuál pesa más es una creencia abierta, no una decisión. La causa (la dispersión entre canales) también es parte de la hipótesis.

## Segmento y personas

Segmento: el dueño que administra solo, sin inmobiliaria. El caso familiar (un hijo o hija administra y el padre o la madre dueños deciden) queda en el borde: su evidencia informa, pero no define el problema.

- Adriana Molina (primary): la sufre. Aumento aplicado tarde, pago sin confirmar, discusiones por expensas.
- Florencia Ledesma (secondary): la sufre desde el borde. No puede confirmar pagos porque no ve la cuenta, y los arreglos se demoran mientras espera la aprobación de los padres; la pérdida de plata no es suya.
- Diego Acosta (secondary, de borde): la sufre del otro lado. Discusiones por el monto, expensas dudosas, arreglo adelantado que tardó en recuperar. Solo tiene sentido como secundario si hay una superficie para el inquilino, y el espacio compartido está aparcado: informa, pero no define el foco, que sigue en la primaria.
- Héctor Ledesma (tertiary): sufre el costo pero no administra. Cobra de menos cuando frena aumentos. Responde la creencia de viabilidad: si paga o no.
- Patricio Echeverría (negative): no la sufre. Tiene sistema y equipo.
- Falta: un segundo propietario dentro del segmento que contraste con Adriana, por ejemplo alguien con 2 unidades y mucho manejo digital que ya armó su propia planilla, o alguien mayor con poco manejo digital cuyo ingreso principal es el alquiler. Generar con `/generate-personas`.

## Señales

Procedencia: **real** es evidencia de usuarios reales (entrevistas, encuestas, datos de uso); **secondary** es research de mercado con fuente; **synthetic** sale de las personas sintéticas; **unverified** es un supuesto sin evidencia. **Todavía no hay ninguna señal real**: ninguna señal de este archivo prueba algo sobre los usuarios, y eso define la agenda de abajo.

| Señal | Provenance | Fuente |
|---|---|---|
| Desde el DNU 70/2023 (20/12/2023) las partes pactan libremente índice y plazo de actualización; conviven tres regímenes según la fecha de firma: ICL anual (2020–2023), semestral (nov–dic 2023) y libre (desde el DNU) | secondary | [Chequeado, 29/05/2024](https://chequeado.com/el-explicador/alquileres-cuanto-duran-y-que-tipos-de-ajustes-se-estan-usando-para-calcular-los-aumentos/); [Diario Judicial](https://www.diariojudicial.com/news-96705-alquileres-cambia-nuevamente) |
| Los contratos firmados bajo las leyes anteriores vencen hasta fines de 2026: desde 2027 casi toda la cartera queda en libre pacto | secondary (inferencia por fechas) | docs/product/evidence/research/2026-12-07-2048-errores-con-costo-del-alquiler.md |
| En el AMBA el ajuste trimestral pasó del 23% (2024) al 46% (2026) y el anual del 17% al 2%; 19% de los contratos no tiene índice definido | secondary | Encuesta Inquilina 2026 vía [Perfil](https://www.perfil.com/economia/inquilinos-endeudados-contratos-mas-caros-y-precarios-las-tensiones-del-mercado-inmobiliario-a-casi-tres-anos-de-la-derogacion-de-la-ley-de-alquileres-aIHLD7n5CK41) y [Mercado](https://mercado.com.ar/economia-y-politica/encuesta-inquilina-2026-mas-hogares-se-endeudan-y-se-acortan-contratos-de-alquiler) |
| Rents es gratis hasta 5 alquileres activos, con ajustes ICL/IPC, alertas, pagos y recibos: todo el segmento tiene una alternativa sin costo | secondary | [rents.ar/precios](https://rents.ar/precios), [Capterra](https://www.capterra.co.uk/software/1110826/Rents) |
| Si un mismo dueño tiene fórmulas distintas en su cartera | unverified | sin evidencia todavía |
| Por qué los dueños del segmento no usan herramientas gratuitas | unverified | sin evidencia todavía; baja prioridad hasta que se sostenga la creencia 1 |
| Aumento aplicado con un mes de atraso: unos $200.000 no reclamados | synthetic | docs/product/personas/adriana-molina.md |
| Dos semanas sin poder confirmar si un mes estaba pago (transferencia desde otra cuenta) | synthetic | docs/product/personas/adriana-molina.md |
| Expensas extraordinarias que terminan en 3–4 idas y vueltas | synthetic | docs/product/personas/adriana-molina.md |
| Arreglo adelantado por el inquilino que tardó dos meses en descontarse | synthetic | docs/product/personas/diego-acosta.md |
| El dueño frena aumentos por no entender el índice y cobra de menos durante meses | synthetic | docs/product/personas/hector-ledesma.md |
| Definición de *error con costo* y sus umbrales | unverified | docs/product/overview.md, supuesto del equipo |

## Resultado de negocio

Ingresos, medidos como **unidades pagas activas a los 3 meses**. Se cobra por unidad; los 3 meses dejan que el aumento y el ciclo de pagos se repitan al menos una vez, para medir problema resuelto y no curiosidad.

## Restricciones

- **Regulatoria:** hoy conviven tres regímenes de ajuste según la fecha de firma (ICL anual, semestral, libre pacto), pero los contratos de las leyes anteriores vencen hasta fines de 2026: desde 2027 casi toda la cartera queda en libre pacto, con índice y frecuencia pactados en cada contrato. Ver señales.
- **Datos personales:** cualquier solución maneja datos de inquilinos (DNI, comprobantes, montos), alcanzados por la Ley 25.326.
- **Moneda e inflación:** se cobra en pesos con inflación alta; un precio fijo en pesos pierde valor en meses.
- **Recursos:** proyecto personal dentro de un curso, sin presupuesto ni equipo. Favorece instrumentos baratos; descarta incentivos pagos o paneles.
- **Fecha:** sin definir por ahora.

## Creencias

Referencias a `docs/product/overview.md`, el registro único de creencias.

- [product] [value] La mayoría de los propietarios con 2 a 5 unidades en Argentina que administran solos tuvo en el último año al menos un error con costo (según la definición de arriba) y lo vive como un problema que quiere resolver, no como un costo normal de alquilar.
- [opportunity: errores-con-costo-del-alquiler] [viability] La mayoría de los errores con costo de los propietarios con 2 a 5 unidades en Argentina que administran solos ocurre en momentos que se repiten durante el contrato (cada aumento, cada mes de pago), y no solo al firmar o al terminar.
- [product] [viability] Los propietarios con 2 a 5 unidades en Argentina que administran solos pagarían alrededor del 2,5% del alquiler por unidad y por mes (unos $15.000 con un alquiler de $600.000), aunque lo comparen con su Excel gratis y no con el 4% a 6% de una inmobiliaria.
- [product] [value] Para los propietarios con 2 a 5 unidades en Argentina que administran solos, el aumento calculado con el índice oficial y avisado solo es la razón principal para cambiar, por encima del estado de pagos o los arreglos.
- [opportunity: errores-con-costo-del-alquiler] [value] Al menos la mitad de los propietarios con 2 a 5 unidades en Argentina que administran solos tiene en su cartera contratos con dos o más fórmulas o frecuencias de ajuste distintas.
- [product] [value] Los propietarios con 2 a 5 unidades en Argentina que administran solos no usan herramientas gratuitas (por ejemplo, Rents) por un motivo que podemos resolver (no les sirve, no la sostienen, el inquilino no la usa), y no solo porque no las conocen. Si es solo desconocimiento, el problema es de distribución y no de producto.

## Agenda de investigación

Las creencias de viabilidad se validan con **señales de negocio** (acción de pago a un precio concreto, unidades pagas activas a los 3 meses), no con lo que la gente dice en una entrevista. Las entrevistas solo explican el porqué.

| Creencia | Instrumento | Decisión que destraba | Para cuándo |
|---|---|---|---|
| [opportunity] [value] Dos o más fórmulas de ajuste en la cartera | `/research-market`: qué se pacta en los contratos nuevos (relevamientos, portales, colegios de martilleros, organizaciones de inquilinos); después, una pregunta en la encuesta | Si se sostiene el "por qué ahora" o la oportunidad pierde urgencia | Primero, antes de diseñar la encuesta |
| [product] [value] Error con costo en el último año, y vivido como problema | Encuesta (G1): frecuencia de cada caso de error con costo en los últimos 12 meses, con regla de decisión; entrevistas (E2): si lo vive como problema o como costo normal | Seguir con la oportunidad, reencuadrarla o descartarla | **Primero** |
| [opportunity] [viability] Los errores se repiten durante el contrato | Señal principal de negocio: piloto pago (concierge) con pocos dueños, midiendo cuántas unidades siguen pagas y activas a los 3 meses. Complemento: línea de tiempo del último error en entrevistas (E3) | Si un pago mensual se sostiene 3 meses o el valor se concentra en momentos puntuales | Antes de `/explore-solutions` |
| [product] [value] El aumento es la razón principal | Entrevistas (E4): el último aumento, el último mes de pagos y, al final, qué le come más tiempo o plata en un año. La encuesta no lo mide | Qué sub-problema priorizar en `/explore-solutions` | Antes de `/explore-solutions` |
| [product] [value] No usan herramientas gratuitas por un motivo que podemos resolver | Ahora, solo como señal y sin nombrar marcas: Q6 de la encuesta (si buscó o probó alguna herramienta) y E2.2 de la entrevista (si buscó alguna forma de evitarlo). Ronda propia de entrevistas, en tres grupos (no buscó / buscó y no probó / probó y dejó), solo si la creencia 1 se sostiene | Si el problema es de producto o de distribución | Después de que se sostenga la creencia 1 |
| [product] [viability] ~2,5% por unidad y por mes (debilitada por el research: Rents es gratis para el segmento) | Prueba de precio con acción, no preguntas de disposición a pagar: se muestra un precio concreto y se pide una acción en la misma semana (dejar sus datos para empezar o pagar una preventa). Tres variantes comparadas: 2,5% del alquiler, 1,5% del alquiler y un precio fijo en pesos (monto a definir). Ancla "gratis": antes de mostrar el precio se registra si la persona conoce una alternativa gratuita, y se compara explícitamente contra ella | **Avanzar** si al menos 30% hace la acción a 2,5%; **descartar** si lo hace menos de 10%. **Entre 10% y 30%:** no avanzar; repetir con la variante que mejor funcionó o cambiar el modelo de cobro | Después de que se sostengan la creencia de error con costo y la de herramientas gratuitas |

## Ideas candidatas (sin evaluar)

Evaluadas el 2026-12-12 en [solutions.md](solutions.md): se eligió para testear `asistente-whatsapp` (A3), una alternativa nueva.

- Espacio compartido entre propietario e inquilino con contrato, pagos, ajustes, vencimientos, servicios y arreglos (del overview). → `parked` en [solutions.md](solutions.md) (A1)
- Aumento calculado con el índice oficial y avisado automáticamente (de una creencia del overview). → `parked` en [solutions.md](solutions.md) (A2)
