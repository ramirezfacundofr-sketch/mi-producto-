---
created: 2026-12-14 20:11
opportunity: errores-con-costo-del-alquiler
solutions: docs/product/opportunities/errores-con-costo-del-alquiler/solutions.md
status: ready
---

# Tests de solución para: errores con costo por perder el control del alquiler

## Por qué testear
Se testea A3 (`asistente-whatsapp`), la alternativa elegida el 2026-12-12. No hay evidencia `real` de nadie que haya reaccionado a un servicio así, ni siquiera a uno parecido. Lo que hay es `secondary` sobre el mercado y `synthetic` sobre el dolor (las entrevistas y la encuesta de ensayo de `notas/ensayo/` no se usan como evidencia). La pregunta que la evidencia no responde es si un dueño real le entrega a un tercero, por WhatsApp, los datos de ajuste de sus alquileres (cláusula, fecha y monto actual) y paga por eso. Si no lo hace, A3 no tiene servicio ni unidades pagas.

## T1. asistente-whatsapp: concierge pago con entrega de datos de ajuste
- **Test status:** ready
- **Designed:** 2026-12-14
- **Revised:** 2026-12-20, antes de la ronda real: el pedido ya no incluye el contrato ni datos del inquilino. No invalida ningún resultado, porque todavía no hay ninguno con dueños reales.
- **Revised:** 2026-12-20, también antes de la ronda real: el día límite cuenta completo y la regla de la zona media cubre los datos incompletos, el pago sin datos completos y a quien respondió sin interés. La señal y los umbrales no cambian. Las métricas del nivel están en [metrics.md](../../features/asistente-whatsapp/metrics.md).
- **Belief under test:** "Los propietarios con 2 a 5 unidades en Argentina que administran solos le mandan a un servicio por WhatsApp los datos de ajuste de sus unidades (cláusula de ajuste, fecha y monto actual) para que les calcule y avise cada aumento." (creencia 9 de `docs/product/overview.md`). El pago del primer mes es el compromiso que hace que mandar los datos cuente como señal. No se testea el precio por separado (creencias 4 y 11). Por eso se registra en qué paso se corta cada dueño: así un resultado intermedio dice qué cambiar.
- **Risk:** [value]
- **Test type:** concierge
- **What we do:**
  1. Se le manda a cada dueño, uno por uno y por WhatsApp, la oferta del servicio tal como está en la propuesta de valor de A3. Unos días antes de cada aumento recibe el monto calculado con el índice de su contrato y un mensaje listo para reenviar al inquilino, con la cuenta verificable. Cada mes se le pregunta si entró el pago de cada unidad y se le lleva el estado. El alta la hacemos nosotros a partir de la cláusula de ajuste, la fecha y el monto actual.
  2. Antes de mostrar el precio se le pregunta si conoce alguna app o herramienta gratis para esto, sin nombrar marcas. Es la ancla "gratis" de la agenda del brief, y se registra para leer el resultado, no para decidir.
  3. Precio concreto: **2,5% del alquiler mensual, por unidad y por mes**, con el monto en pesos ya calculado para su alquiler (por ejemplo, $15.000 con un alquiler de $600.000). Se compara contra la inmobiliaria (4% a 6%), que es el ancla de un servicio delegado. Sin permanencia: se da de baja cuando quiera. No se ofrece devolución, porque cambiaría el compromiso que se mide.
  4. El pedido, en el mismo mensaje: que en los próximos 7 días mande, de cada unidad que quiera sumar, la cláusula de ajuste (foto tapando nombres y DNI, o escrita), la fecha de inicio o del último ajuste y el monto actual, y pague el primer mes de esas unidades (alias o link de pago).
  5. Un solo recordatorio, al día 3 o 4, a quien no haya hecho nada. No se insiste más: más empujones inflan la señal.
  6. A quien manda los datos y paga se le da el servicio de verdad, a mano. El test no termina con una promesa incumplida.
- **With whom:** dueños **reales** del segmento: 2 a 5 unidades en Argentina, administran solos y deciden ellos (no los marcados **borde** ni los que trabajan en inmobiliarias o software para alquileres). Mínimo 10 dueños que reciban la oferta.
  - **Reclutamiento:** los que dejaron el opt-in en la encuesta real (`evidence/surveys/2026-12-09-2049-errores-con-costo-del-alquiler.md`) **y dieron un permiso aparte para recibir una oferta**. El opt-in de la encuesta dice "No vendemos nada" y que el contacto se usa solo para coordinar la charla y se borra después: no se le puede mandar una oferta paga a nadie sin ese segundo permiso (Ley 25.326 y la palabra dada). El permiso es la pregunta **R4** de la encuesta (agregada el 2026-12-14): solo reciben la oferta los que dijeron que sí en R4, aunque hayan dicho que no a la charla. Para quien haya respondido sin R4, el permiso se pide al cerrar la entrevista, como pedido aparte de mandarle un mensaje después. La oferta se manda **después** de la entrevista, nunca antes ni durante, para no contaminarla.
  - Si con el opt-in no se llega a 10, se completa con dueños contactados uno por uno en el grupo de Facebook ALQUILER DUEÑO DIRECTO (con permiso del admin) o en avisos "dueño directo" de Zonaprop, Argenprop o Mercado Libre, con las mismas preguntas de screening antes de la oferta.
  - El opt-in de la encuesta de ensayo es `synthetic` y no sirve para reclutar: el test no arranca hasta que haya dueños reales.
  - Se registra el canal de cada dueño. La red personal paga "para ayudar", y por eso se lee aparte (ver la regla de decisión).
- **Material needed:** lo mínimo para producir la señal:
  - El mensaje de oferta por WhatsApp, con qué hace y qué no hace el servicio, el precio en % y en pesos, y el pedido con plazo de 7 días.
  - El mensaje de recordatorio.
  - Una nota corta de datos personales: qué se hace con lo que manda, dónde se guarda, quién los ve y cómo pedir que se borren.
  - El medio de pago: alias o link de pago por monto.
  - Una **planilla de registro** por dueño: canal, conoce alternativa gratis (sí/no), unidades que tiene, fecha de la oferta, si respondió, si mandó los datos de ajuste (cuántas unidades, completos o no), si pagó (cuántas unidades, monto), en qué paso se cortó y qué dijo para cortarse (textual).
  - Se deja afuera a propósito: landing, app, formulario, bot, automatización del cálculo. Nada de eso lo observa este test.
  - Antes de cobrar, resolver cómo se factura si alguien pide comprobante.
- **Material:** [materials/t1-asistente-whatsapp/](materials/t1-asistente-whatsapp/) (2026-12-14): [mensajes por WhatsApp](materials/t1-asistente-whatsapp/mensajes-whatsapp.md) (pregunta del ancla, oferta, nota de datos personales, recordatorio y contacto directo para completar los 10) y [planilla de registro](materials/t1-asistente-whatsapp/planilla-registro.md) ([CSV](materials/t1-asistente-whatsapp/planilla-registro.csv)). Antes de la primera oferta: completar el alias o link de pago, dónde se guardan los datos y en cuántos días se borran, y resolver la facturación.
- **Duration:** 7 días corridos por dueño desde que recibe la oferta. El día límite (fecha de la oferta + 7) cuenta completo. La ronda se cierra cuando el último dueño cumple sus 7 días.
- **Signal and threshold:** cuántos de los dueños que recibieron la oferta, dentro de los 7 días, **mandan los datos de ajuste completos (cláusula, fecha y monto actual) de al menos una unidad y pagan el primer mes de esa unidad**. Quien manda datos sin pagar, o promete que "la semana que viene", no cuenta. El umbral se lee sobre todos los dueños que recibieron la oferta, no sobre los que respondieron.
  - **Pasa:** 30% o más (3 o más de cada 10).
  - **Falla:** 10% o menos (1 o ninguno de cada 10).
  - **Zona media:** más de 10% y menos de 30%.
  - Con menos de 10 dueños que reciban la oferta, el resultado es `inconclusive` y se sigue reclutando.
  - Sin umbral, solo para leer: unidades pagas por dueño (el resultado de negocio se mide en unidades), si conocían una alternativa gratis y cuántos minutos lleva dar de alta cada unidad (se usa en un test aparte de la creencia 12).
- **Decision rule:**
  - **continue** si pasa, y también pasa sin contar a los dueños de la red personal. Si el 30% depende de la red personal, el resultado es `inconclusive` y se repite con dueños de fuera de la red.
  - **discard** si falla: A3 se descarta en esta forma y la creencia 9 se propone como `weakened`.
  - **change** en la zona media. Se repite con una sola variante, elegida según el paso donde se cortaron más dueños:
    - Si respondieron con interés pero no mandaron los datos (incluye a quien los mandó incompletos y a quien pagó sin completarlos), no hay un pedido más chico para probar: T2 cambia una sola cosa, elegida según lo que dijeron al cortarse (textual).
    - Si respondieron sin interés, T2 también cambia una sola cosa, elegida según lo que dijeron (textual).
    - Si mandaron los datos completos pero no pagaron, se repite con otro precio: 1,5% del alquiler.
    - Si la mayoría ni respondió, o hay empate, se repite con otro precio (1,5%).
    - La variante nueva es otra versión de A3 y lleva su propio test (T2), con el mismo umbral.
- **Expected provenance:** real. Ensayar los mensajes con un compañero o con la persona sintética sirve para pulirlos, pero es `synthetic`: no cuenta para el umbral ni anota creencias.
- **Next step if it passes:** seguir dando el servicio 3 meses a los que pagaron (el piloto concierge de la agenda del brief), con su propio diseño y umbral, para las creencias 10 (aplican el aumento en fecha), 11 (unidades pagas y activas a los 3 meses) y 12 (minutos por unidad y por mes). Recién después, spec.

## Results

### T1 · ensayo del 2026-12-14 (`synthetic`)
- **Qué se hizo:** ensayo de los mensajes 0, 1 y 2 con una IA haciendo el rol de un dueño. Perfil: Claudio, 58 años, 3 departamentos en Caballito y Flores (uno ICL anual, dos IPC trimestral), cobra por transferencia. No es una persona del segmento.
- **Con quién y cuántos:** 1 rol simulado. Procedencia: `synthetic`.
- **Resultado:** no se compara con el umbral. Sirve para pulir el material, no como evidencia sobre los dueños. T1 sigue en `ready`; la ronda real (mínimo 10 dueños reales) está pendiente. El ensayo no se carga en la planilla de registro.
- **Paso por paso:**
  - Mensaje 0: nombró una app que le recomendó el hijo y que nunca bajó; lleva todo en un Excel.
  - Oferta: entendió qué hace el servicio. Preguntó qué pasa si el índice sale tarde. Le gustó que no se le escriba al inquilino.
  - Precio: $13.750 por unidad con un alquiler de $550.000, $41.250 por las tres. Lo comparó con la inmobiliaria ("casi la mitad") y con hacerlo él mismo ("algo que hago yo en un rato").
  - Contratos: no quiso mandar los datos del inquilino ("¿Para qué necesitás el DNI del inquilino?"); ofreció solo la cláusula de ajuste y la fecha de una unidad. La nota de datos no le alcanzó: "¿y vos quién sos, tenés empresa?".
  - Pago: no pagó. "Probemos con uno primero y si funciona te sumo los otros."
  - Recordatorio: no hizo falta; contestó el mismo día.
  - Paso de corte: `interés-sin-contratos`.
  - Malentendido: leyó "con la cuenta para que la pueda chequear" como una cuenta bancaria, no como el cálculo.
- **Ajustes al material antes de la ronda real:** "la cuenta" pasa a "el cálculo"; el pedido dice que se puede empezar con una sola unidad y muestra el precio por unidad; la nota de datos dice quién da el servicio, cómo se factura y para qué se usan los datos del inquilino; hay una respuesta preparada para el índice que sale tarde.
- **Lo que no dice:** si los dueños reales mandan contratos y pagan. Las objeciones al DNI y al precio salen de un perfil armado por nosotros: no eligen ninguna variante de la regla de decisión.

## Decision
Sin decisión sobre A3: el único resultado es un ensayo `synthetic`. Pendiente: la ronda real de T1 con al menos 10 dueños del segmento.
