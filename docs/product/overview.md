# Alquileres en orden

mode: new · commercial

Un espacio compartido entre el propietario (o quien administra) y el inquilino donde vive todo lo del alquiler: contrato, pagos, ajustes, vencimientos, servicios y arreglos, que hoy está repartido entre WhatsApp, mail, transferencias y Excel. El propietario ve sus unidades, el estado de cada contrato y de cada pago, y la fecha del próximo aumento. El inquilino ve cuándo vence y cuándo se actualiza el contrato, el monto actualizado, la carga mensual de servicios, sus pedidos de arreglo y los contactos útiles. Mercado inicial: Argentina.

## Para quién

- **Segmento principal (paga):** propietarios con 2 a 5 unidades en Argentina que administran solos sus alquileres, sin inmobiliaria.
- **Segundo track (paga, se valida después):** inmobiliarias chicas en Argentina que administran alquileres de terceros, y los dueños que hoy les pagan para no tener contacto con el inquilino. Lo tratamos como un track separado, que se valida después del segmento principal, para no mezclar señales de problema, precio y ciclo de venta.
- **El otro lado (usa, no paga):** el inquilino.

## Resultado de negocio

Ingresos, medidos como **unidades pagas activas a los 3 meses**. Se cobra por unidad; los 3 meses dejan que el aumento y el ciclo de pagos se repitan al menos una vez, para medir problema resuelto y no curiosidad.

## Creencias no verificadas

Ordenadas por impacto × incertidumbre. La próxima a atacar es la 1 (si el error con costo existe y se vive como problema): si es falsa, el resto no importa. La 8 (herramientas gratuitas) baja de prioridad: solo importa si la 1 se sostiene. Mientras tanto se escucha como señal en la encuesta y en las entrevistas, sin nombrar marcas. La competencia real hoy es el workaround (Excel, WhatsApp, la memoria del dueño), no una app en particular. Todavía no hay entrevistas: todo lo que sigue es supuesto.

**Error con costo:** cualquiera de estos casos en un contrato: un aumento no cobrado o cobrado tarde por al menos un mes; un monto en discusión que requirió 3 o más intercambios; un mes sin poder confirmar si estaba pago; servicios o expensas impagas al final del contrato; o 2 horas o más en un mes resolviendo un tema del alquiler.

1. [product] [value] La mayoría de los propietarios con 2 a 5 unidades en Argentina que administran solos tuvo en el último año al menos un error con costo (según la definición de arriba) y lo vive como un problema que quiere resolver, no como un costo normal de alquilar.
2. [opportunity: errores-con-costo-del-alquiler] [viability] La mayoría de los errores con costo de los propietarios con 2 a 5 unidades en Argentina que administran solos ocurre en momentos que se repiten durante el contrato (cada aumento, cada mes de pago), y no solo al firmar o al terminar.
3. [product] [value] Cuando usan el espacio compartido con su inquilino, los propietarios con 2 a 5 unidades en Argentina que administran solos dedican al menos 50% menos de mensajes y recordatorios a coordinar pagos, aumentos y arreglos.
4. [product] [viability] Los propietarios con 2 a 5 unidades en Argentina que administran solos pagarían alrededor del 2,5% del alquiler por unidad y por mes (unos $15.000 con un alquiler de $600.000), aunque lo comparen con su Excel gratis y no con el 4% a 6% de una inmobiliaria. — weakened by [docs/product/evidence/research/2026-12-07-2048-errores-con-costo-del-alquiler.md] (2026-12-07): Rents es gratis hasta 5 alquileres con ajustes, alertas, pagos y recibos; el comparable es gratis, no el Excel
5. [product] [value] Para los propietarios con 2 a 5 unidades en Argentina que administran solos, el aumento calculado con el índice oficial y avisado solo es la razón principal para cambiar, por encima del estado de pagos o los arreglos.
6. [opportunity: errores-con-costo-del-alquiler] [value] Al menos la mitad de los propietarios con 2 a 5 unidades en Argentina que administran solos tiene en su cartera contratos con dos o más fórmulas o frecuencias de ajuste distintas.
7. (Segundo track) [product] [viability] Las inmobiliarias chicas en Argentina que administran alquileres de terceros pagarían un precio fijo por contrato y por mes, entre $4.000 y $8.000 según el tramo (entre 0,7% y 1,3% del alquiler), para ahorrar horas de administración y reclamos.
8. [product] [value] Los propietarios con 2 a 5 unidades en Argentina que administran solos no usan herramientas gratuitas (por ejemplo, Rents) por un motivo que podemos resolver (no les sirve, no la sostienen, el inquilino no la usa), y no solo porque no las conocen. Si es solo desconocimiento, el problema es de distribución y no de producto.
9. [feature: asistente-whatsapp] [value] Los propietarios con 2 a 5 unidades en Argentina que administran solos le mandan a un servicio por WhatsApp los datos de ajuste de sus unidades (cláusula de ajuste, fecha y monto actual) para que les calcule y avise cada aumento. — la más riesgosa de la alternativa elegida en [opportunities/errores-con-costo-del-alquiler/solutions.md](opportunities/errores-con-costo-del-alquiler/solutions.md)
10. [feature: asistente-whatsapp] [value] Los propietarios que reciben el aviso con el monto calculado antes de la fecha aplican el aumento en la fecha del contrato en la mayoría de los aumentos de sus primeros 3 meses.
11. [feature: asistente-whatsapp] [viability] La mayoría de las unidades que entran al servicio con un precio por unidad siguen pagas y activas a los 3 meses. (El precio se fija en /design-solution-tests.)
12. [feature: asistente-whatsapp] [feasibility] Una persona puede atender el aviso de aumentos y el control de pagos con menos de 20 minutos por unidad y por mes. (Umbral supuesto, a revisar en /design-solution-tests.)
