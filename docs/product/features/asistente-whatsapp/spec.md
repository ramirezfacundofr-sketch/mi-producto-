# Asistente de alquileres por WhatsApp
created: 2026-12-20 10:02

> **Estado de la apuesta: la creencia 9 sigue sin probar.** Ningún dueño real mostró todavía que mande los datos de ajuste de sus unidades y pague por unidad. La prueba T1 solo se ensayó con un rol simulado (`synthetic`), no con dueños reales, y ese ensayo no es evidencia. La ronda real está pendiente. Todo lo que sigue se especifica sobre un supuesto.

## Problema
El dueño que administra solo de 2 a 5 unidades lleva contratos con fórmulas distintas, aplica aumentos tarde o mal calculados, pasa meses sin poder confirmar un pago y discute montos. Cada error le cuesta plata o tiempo. En el AMBA el ajuste trimestral pasó del 23% al 46% entre 2024 y 2026, así que hay más momentos en que equivocarse (`secondary`).

No hay ninguna señal `real` de que los dueños vivan esto como un problema a resolver (creencia 1).

> Evidencia (`synthetic`, persona, no es una cita de un usuario): "Lo tengo todo en mi Excel y en el WhatsApp. Funciona... hasta el mes en que no funciona." — Adriana Molina, [persona](../../personas/adriana-molina.md)
>
> Evidencia (`secondary`): aumento del ajuste trimestral, [research de mercado](../../evidence/research/2026-12-07-2048-errores-con-costo-del-alquiler.md)

## Para quién
- **Adriana Molina (primary):** 4 departamentos, contratos con reglas distintas, los administra sola con Excel y WhatsApp.
- **Florencia Ledesma (secondary):** administra las unidades de sus padres. No ve la cuenta y necesita saber qué entró. Está en el borde del segmento: informa, pero no define la primera versión, y T1 no la incluye.

## Recorrido de usuario
*Recorrido supuesto: no sale de entrevistas. Se arma con la propuesta de valor de A3 y la persona `synthetic`.*

1. **Disparador:** Adriana aplica un aumento tarde, o ve venir el próximo y no está segura de la fórmula.
2. **Oferta:** recibe por WhatsApp qué hace el servicio, qué no hace y cuánto cuesta por unidad.
3. **Alta:** manda la cláusula de ajuste, la fecha y el monto actual de cada unidad que quiere sumar, y paga el primer mes. Puede empezar con una sola. No carga nada.
4. **Confirmación:** recibe un resumen de cada unidad (índice, frecuencia, monto actual, próxima fecha) y corrige lo que esté mal.
5. **Aviso:** antes de cada aumento recibe el monto nuevo, el cálculo paso a paso y un mensaje listo para reenviar al inquilino.
6. **Pagos:** una vez por mes responde si entró el pago de cada unidad.
7. **Resultado (acá llega el valor):** aplica el aumento en la fecha del contrato sin hacer la cuenta, y sabe qué unidad está paga sin abrir el Excel.

## Alcance de la primera versión
- La atiende una persona, a mano, por WhatsApp. No hay app, portal, formulario, bot ni cálculo automático.
- Precio: 2,5% del alquiler, por unidad y por mes, sin permanencia. Es el precio que T1 pone a prueba, no uno validado (la creencia 4 está `weakened`).
- El inquilino no se registra ni recibe mensajes del servicio: el dueño reenvía.
- **Fuera de alcance:** cobrar o mover plata, leer el banco del dueño, reclamar deudas al inquilino, arreglos, colocación, contratos nuevos e impuestos.

## Historias de usuario críticas

### Alta sin cargar nada
Como Adriana, quiero sumar una unidad mandando solo la cláusula de ajuste, la fecha y el monto actual, para no pasar horas cargando datos antes de que me sirva.

Criterios de aceptación:
- [ ] El alta se completa solo con mensajes de WhatsApp: fotos o texto, sin formularios.
- [ ] No se piden el contrato ni datos del inquilino; si llegan en una foto, no se guardan.
- [ ] Antes de mandar nada, el dueño recibe quién da el servicio, para qué se usan los datos, dónde se guardan, quién los ve y cómo pedir que se borren.
- [ ] El dueño recibe por unidad un resumen con índice, frecuencia, monto actual y próxima fecha de aumento, y lo confirma o corrige antes del primer aviso.
- [ ] Si una foto no se lee o falta la cláusula, la fecha o el monto, se pide eso puntual y la unidad queda como incompleta.
- [ ] Se puede sumar una sola unidad y agregar las demás después.

Traza a: propuesta de valor de A3 en [solutions.md](../../opportunities/errores-con-costo-del-alquiler/solutions.md)

### Aviso del aumento con el monto calculado
Como Adriana, quiero recibir antes de cada fecha el monto nuevo y un mensaje listo para reenviar, para no cobrar tarde ni tener que defender la cuenta.

Criterios de aceptación:
- [ ] El aviso llega antes de la fecha de aumento del contrato.
- [ ] Muestra monto anterior, monto nuevo, índice, período, valores usados y fecha desde la que rige.
- [ ] El mensaje para el inquilino se puede reenviar tal cual, sin editar, y trae el cálculo paso a paso.
- [ ] Si el índice todavía no se publicó, el dueño recibe un aviso que lo dice, sin un monto presentado como definitivo.
- [ ] Si el contrato no define índice, no se inventa uno: se le pregunta al dueño qué pactó.

Traza a: propuesta de valor de A3; creencia 10

### Estado de los pagos por unidad
Como Adriana, quiero que cada mes me pregunten qué entró, para saber qué unidad está paga sin revisar el Excel.

Criterios de aceptación:
- [ ] Una vez por mes, el dueño recibe una pregunta que nombra cada unidad activa.
- [ ] Cada unidad queda como paga, impaga o sin confirmar.
- [ ] Si el dueño no responde, la unidad queda sin confirmar, nunca como paga.
- [ ] El dueño puede pedir el estado en cualquier momento y recibe todas sus unidades en un solo mensaje.
- [ ] El servicio no le escribe al inquilino.

Traza a: propuesta de valor de A3; frustración de pago sin confirmar de Adriana (`synthetic`)

### Irme y que borren mis datos
Como Adriana, quiero darme de baja y que borren lo que mandé, para no dejar datos de mis alquileres en manos de un tercero.

Criterios de aceptación:
- [ ] El dueño puede darse de baja con un mensaje, sin permanencia ni costo.
- [ ] Si pide borrar, se borran fotos y datos en el plazo que se le informó y se le confirma cuando está hecho.
- [ ] Quien manda datos y no sigue (no paga) queda borrado sin tener que pedirlo.
- [ ] Borrar una unidad no borra las demás.

Traza a: restricción de Ley 25.326 del [brief](../../opportunities/errores-con-costo-del-alquiler/brief.md); nota de datos del material de T1

## Hipótesis
Creemos que los dueños con 2 a 5 unidades en Argentina que administran solos **van a mandar por WhatsApp los datos de ajuste de sus unidades y a pagar el primer mes por unidad**, porque prefieren delegar el cálculo y el control antes que seguirlos ellos o pagar una inmobiliaria.

Estamos equivocados si, de al menos 10 dueños reales que reciben la oferta, 10% o menos manda los datos completos de al menos una unidad y paga esa unidad dentro de los 7 días. Pasa con 30% o más, también sin contar la red personal. Entre los dos valores se cambia una variable y se vuelve a probar. Son los umbrales de T1.

## Alternativas consideradas
Exploradas en: docs/product/opportunities/errores-con-costo-del-alquiler/solutions.md
- `espacio-compartido` — aparcada: nada indica que los inquilinos usen un portal.
- `aumento-avisado` — aparcada: es la función que el mercado da gratis.
- `cobro-por-unidad` — descartada como producto: no genera unidades pagas ni cubre el efectivo.
- `plantilla-ajustes` — descartada como producto: no hay cobro por unidad y compite con opciones gratis.

## Probado antes de la spec
Probado en: docs/product/opportunities/errores-con-costo-del-alquiler/solution-tests.md
- riskiest belief not tested (declared) · creencia 9: los dueños mandan los datos de ajuste de sus unidades y pagan por unidad
- T1 concierge pago con entrega de datos de ajuste — `ready`, sin resultado. Se revisó el 2026-12-20, antes de la ronda real, para sacar los datos del inquilino: la spec y el test prueban la misma versión. Hubo solo un ensayo `synthetic`, que no cuenta como evidencia ni anota creencias.

El diseño de T1 preveía spec recién después de que pasara y de un piloto de 3 meses. Esta spec se adelanta a eso: si T1 da `discard` o `change`, hay que revisarla.

Métricas: docs/product/features/asistente-whatsapp/metrics.md (nivel 1)

## Decisiones de diseño

**Sin datos del inquilino (decidido el 2026-12-20).** El servicio pide la cláusula de ajuste, la fecha de inicio o del último ajuste y el monto actual. Para la cuenta no hace falta el DNI ni el contrato, y pedir menos reduce los datos personales a cuidar (Ley 25.326). La pregunta surgió del ensayo; la respuesta no se apoya en él como evidencia.

## Preguntas de diseño abiertas

- **Anticipación del aviso:** cuántos días antes. Recomendación: 10 días corridos, y avisar la demora si el índice aún no salió.
- **Índice que sale tarde:** qué hace el servicio. Recomendación: avisar antes de la fecha que falta el dato y mandar el monto apenas se publique, sin estimarlo.

## Supuestos
El registro está en [overview.md](../../overview.md). Ninguno está verificado.
- [feature: asistente-whatsapp] [value] Creencia 9: los dueños le mandan al servicio la cláusula de ajuste, la fecha y el monto actual de sus unidades. **Sin probar.** El pago por unidad es el compromiso que T1 exige junto con el envío.
- [feature: asistente-whatsapp] [value] Creencia 10: con el aviso previo aplican el aumento en fecha en la mayoría de los casos de sus primeros 3 meses.
- [feature: asistente-whatsapp] [viability] Creencia 11: la mayoría de las unidades pagas sigue activa a los 3 meses.
- [feature: asistente-whatsapp] [feasibility] Creencia 12: una persona atiende cada unidad en menos de 20 minutos por mes.

También pesan sobre esta apuesta las creencias de producto 1, 4 (`weakened`), 5 y 8.
