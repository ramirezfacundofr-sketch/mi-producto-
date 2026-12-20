# Plan de exposición: Asistente de alquileres por WhatsApp
created: 2026-12-20 10:27

> **Nada de este plan está probado.** La creencia 9 no tiene evidencia `real`. Los ensayos no se usan en ningún umbral.

Spec: [spec.md](spec.md) · Test del nivel 1: [T1 en solution-tests.md](../../opportunities/errores-con-costo-del-alquiler/solution-tests.md) · Creencias: [overview.md](../../overview.md)

## Hipótesis
De la spec: los dueños con 2 a 5 unidades en Argentina que administran solos **van a mandar por WhatsApp los datos de ajuste de sus unidades y a pagar el primer mes por unidad**, porque prefieren delegar el cálculo y el control antes que seguirlos ellos o pagar una inmobiliaria.

El nivel 1 resuelve esta hipótesis. Los niveles 2 a 4 prueban las creencias 10, 11 y 12, que solo importan si la 9 se sostiene.

## Secuencia

| Nivel | Qué se enciende | Creencia | Cuándo se decide |
|---|---|---|---|
| 1 | Oferta y alta pagas | 9 | Al cerrar la ronda de T1 |
| 2 | Aviso del aumento | 10 | Cuando cada dueño cumple 3 meses |
| 3 | Estado de pagos y renovación mensual | 11 | Mismo grupo y plazo que el 2, decisión aparte |
| 4 | Altas abiertas a más dueños | 12 | Después del 2 y el 3, con minutos anotados desde la primera alta |

**Reglas comunes**
- Solo cuentan dueños reales del segmento. Cada resultado se lee también sin la red personal. Si solo pasa con ella, es `inconclusive`.
- Los 3 meses corren desde el alta de cada dueño.
- Si no se llega al mínimo, el resultado es `inconclusive`: no confirma ni debilita la creencia.
- Quien pagó recibe el servicio desde el primer día, aunque el nivel 2 todavía no tenga su mínimo. Si el plan se frena, se completa el mes pagado y se borran los datos.

## Nivel 1: Oferta y alta pagas
- **Qué se muestra:** la oferta, el precio (2,5% por unidad y por mes), la nota de datos y el alta por mensajes con un resumen para confirmar. No se construye nada.
- **Creencia (9):** los dueños mandan los datos de ajuste de sus unidades y pagan por unidad.
- **Audiencia:** al menos 10 dueños con 2 a 5 unidades, que administran solos y dieron permiso para recibir una oferta. La lista se cierra antes de empezar.
- **Duración:** 7 días por dueño. La ronda cierra con el último.
- **Señal:** dueños que, dentro de los 7 días, mandan los datos completos de al menos una unidad y pagan su primer mes, sobre todos los que recibieron la oferta.
- **Avanza si:** 30% o más, también sin la red personal.
- **Frena si:** 10% o menos. Se descarta esta forma del servicio y no se abre ningún nivel.
- **Entre los dos:** se cambia una variable según la regla de T1 y se repite. Los demás niveles siguen cerrados.

## Antes de abrir los niveles 2 y 3: completar el grupo
- **Mínimo:** 10 dueños que pagan, 20 unidades pagas y 15 aumentos previstos en los 3 meses, de al menos 8 dueños.
- **Cómo:** la misma oferta y el mismo precio, con prioridad para dueños con un aumento próximo. Los que pagaron en el nivel 1 cuentan.
- **Tope:** 8 semanas o 40 ofertas en total. Con 30% de conversión hacen falta unas 34.
- **Si no se llega:** los niveles no se abren. Se atiende a quienes pagaron, y lo que se vea sirve para aprender, no para decidir.

## Nivel 2: Aviso del aumento con el monto calculado
- **Qué se muestra:** se suma el aviso previo, con el monto, el cálculo paso a paso y el mensaje para reenviar. Se hace a mano.
- **Creencia (10):** los dueños que reciben el aviso antes de la fecha aplican el aumento en la fecha del contrato.
- **Audiencia:** dueños del grupo con al menos un aumento en sus primeros 3 meses.
- **Duración:** 3 meses por dueño.
- **Señal:** aumentos en que el dueño pidió el monto nuevo desde el período que correspondía, sobre los avisados a tiempo. Se le pregunta después de cada fecha. Si lo postergó o pactó menos, no cuenta y se anota el motivo.
- **Avanza si:** 70% o más, con al menos 15 aumentos de 8 dueños (11 de 15).
- **Frena si:** 50% o menos. No se automatiza el aviso y se revisa la propuesta de valor según los motivos.
- **Entre los dos:** se cambia una sola cosa (la anticipación o el mensaje) y se mide con los aumentos siguientes.
- **Control propio:** los avisos que salen tarde se excluyen. Si superan el 20%, el resultado es `inconclusive`, porque falló el servicio y no el dueño.

## Nivel 3: Estado de pagos y renovación mensual
- **Qué se muestra:** se suman la pregunta mensual por cada pago, el estado de todas las unidades en un mensaje y el cobro de cada mes. Se hace a mano.
- **Creencia (11):** la mayoría de las unidades que entran pagando siguen pagas y activas a los 3 meses.
- **Audiencia:** el mismo grupo, en paralelo con el nivel 2.
- **Duración:** 3 meses por dueño, más 7 días para renovar.
- **Señal:** unidades que pagaron los 3 meses y también el cuarto, sobre todas las que pagaron el primero. Las que se van porque terminó el alquiler cuentan como perdidas y se anotan aparte.
- **Avanza si:** 70% o más, con al menos 20 unidades de 10 dueños (14 de 20).
- **Frena si:** 50% o menos. No se suman dueños y se revisa el modelo de cobro.
- **Entre los dos:** se pregunta a quienes se fueron por qué, se cambia una variable y se prueba con un grupo nuevo.

## Cómo se combinan las decisiones 2 y 3

| Creencia 10 | Creencia 11 | Qué se hace |
|---|---|---|
| Avanza | Avanza | Se decide el nivel 4 |
| Avanza | Frena | El aviso sirve, pero el pago mensual no se sostiene. Se prueba otro cobro, por ejemplo por aumento |
| Frena | Avanza | Pagan por otro motivo. Se averigua cuál y se reescribe la propuesta antes de sumar dueños |
| Frena | Frena | Se cierra el servicio y se vuelve a las alternativas |

Si alguna queda en zona media o `inconclusive`, el nivel 4 espera.

## Nivel 4: Altas abiertas a más dueños
- **Qué se muestra:** el mismo servicio, ahora abierto a dueños fuera del grupo. Hasta acá el cupo está cerrado.
- **Creencia (12):** una persona atiende el aviso y el control de pagos con menos de 20 minutos por unidad y por mes.
- **Audiencia:** dueños del segmento que piden entrar después del cierre del grupo.
- **Duración:** la decisión no suma espera, porque usa los minutos ya anotados. Después de abrir, se controla una vez por mes.
- **Señal:** minutos totales de avisos, pagos, consultas y correcciones, divididos por las unidades activas de cada mes. El alta y el reclutamiento se anotan aparte.
- **Avanza si:** el promedio de los 3 meses es menor a 20 minutos, con al menos 20 unidades al inicio. Se abre el cupo y sigue a mano.
- **Frena si:** es de 20 minutos o más. No se abre el cupo: se automatiza solo la tarea que más tiempo lleva y se vuelve a medir.

## Mecanismo de exposición
**Incremental y a mano, sin feature flags.** No hay software que encender: una persona decide a quién le ofrece cada cosa. Si un nivel justifica automatizar, se revisa solo para esa tarea.

## Validaciones en paralelo
- **Creencia 1 (el problema existe):** tampoco tiene evidencia `real`. La encuesta y las entrevistas ayudan a explicar por qué falla o pasa el nivel 1.
- **Precio (creencia 4, `weakened`):** T1 prueba un solo precio. Que pase no dice que sea el mejor.
- **Facturación y datos personales:** hay que resolver cómo se factura, dónde se guardan los datos y en cuántos días se borran antes de la primera oferta.

## Registro desde la primera alta
- [Registro mensual por unidad](../../opportunities/errores-con-costo-del-alquiler/materials/t1-asistente-whatsapp/registro-mensual.md): minutos por tarea, fecha del aviso, aumento aplicado y renovación. Los minutos del alta siguen en la [planilla de T1](../../opportunities/errores-con-costo-del-alquiler/materials/t1-asistente-whatsapp/planilla-registro.md).

## Preguntas abiertas
- **¿Hay acceso a unos 34 dueños reales?** Es el mayor riesgo práctico del plan.
- **¿Aplicaban los aumentos a tiempo antes del servicio?** Sin ese dato, el nivel 2 muestra que cumplen, pero no que sea gracias al aviso. Recomendación: preguntarlo después del pago, para no cambiar T1.
- **¿Qué tan firme es un resultado con 10 dueños?** Si la conversión real fuera 10%, T1 pasaría igual un 7% de las veces. Si fuera 30%, pasaría solo un 62%. Los umbrales de los niveles 2 y 3 también orientan, no demuestran.
