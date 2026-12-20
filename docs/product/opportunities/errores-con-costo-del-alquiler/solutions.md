---
created: 2026-12-12 10:24
opportunity: errores-con-costo-del-alquiler
status: chosen
chosen: asistente-whatsapp
---

# Soluciones para: errores con costo por perder el control del alquiler

## Qué dice la evidencia hoy
- No hay ninguna señal `real`. Lo que hay sobre usuarios es `synthetic`: las personas, más una encuesta de ensayo (n=40) y 12 entrevistas de ensayo en `notas/ensayo/`, que no se usan como apoyo en este archivo.
- Creencia 1 ([product] [value], error con costo vivido como problema): sin anotación y sin verificar.
- Creencia 4 ([product] [viability], ~2,5% por unidad): `weakened` por research `secondary`. Rents es gratis hasta 5 unidades y hay calculadoras de aumento gratis.
- Creencia 5 ([product] [value], el aumento como razón principal): el research la contradice en parte, porque calcular el aumento ya es gratis (`secondary`).
- La agenda del brief pedía resolver las creencias 2 y 5 antes de este paso; no se resolvieron. Por eso la columna Desirable da `unknown` en todas las alternativas.

## Punto de partida: lo que hacen hoy
`assumption`: llevan el control con planilla, WhatsApp, cuaderno y memoria, y a veces con un familiar que hace la cuenta. Cuando el aumento llega tarde, absorben la diferencia. El research lo registra como "[conocimiento del modelo — verificar]" (docs/product/evidence/research/2026-12-07-2048-errores-con-costo-del-alquiler.md). El ensayo describe lo mismo, pero es `synthetic`. Es lo primero que hay que verificar con dueños reales.

## Alternativas
### A1. Espacio compartido entre propietario e inquilino (`espacio-compartido`)
Plataforma de dos lados con contrato, próximo aumento, comprobantes, servicios y arreglos. Ataca los cuatro sub-problemas, sobre todo las discusiones por el monto y los pagos sin confirmar. Para Adriana Molina (primary) y Diego Acosta (secondary, de borde). Reemplaza WhatsApp, Excel y las transferencias sueltas. Idea aparcada del overview.

### A2. Aumento calculado y avisado automáticamente (`aumento-avisado`)
Herramienta en la que el dueño carga cada contrato con su índice y frecuencia. Calcula con el índice oficial y avisa antes de la fecha. Ataca el sub-problema 1. Para Adriana (primary) y Héctor Ledesma (tertiary). Reemplaza la fila del Excel, la calculadora online y la memoria. Idea aparcada de una creencia del overview.

### A3. Administración liviana por WhatsApp (`asistente-whatsapp`)
Servicio hecho por otro, sin app. El dueño manda la cláusula de ajuste, la fecha y el monto actual de cada unidad, sin datos del inquilino, y el alta la hacemos nosotros (cambio del 2026-12-20; antes mandaba los contratos). Unos días antes de cada aumento recibe por WhatsApp el monto calculado y un mensaje listo para reenviar al inquilino con la cuenta verificable. Cada mes se le pregunta si entró el pago de cada unidad y se lleva el estado. Al principio lo atiende una persona. Ataca los aumentos tarde o mal calculados, los pagos sin confirmar y las discusiones por el monto. Para Adriana (primary) y Florencia Ledesma (secondary). Reemplaza al familiar que hace la cuenta y a la inmobiliaria.

### A4. Cobro atribuible por unidad (`cobro-por-unidad`)
No es software. Es una regla de pago: un alias o cuenta virtual por departamento, concepto obligatorio y lista de pagadores declarada al firmar o al renovar, más una plantilla de mensaje para los inquilinos actuales. Ataca el sub-problema 2. Para Adriana y Florencia. Reemplaza buscar en el resumen nombres que no se reconocen.

### A5. Planilla modelo con índices y alertas (`plantilla-ajustes`)
Google Sheet para copiar: una fila por contrato, que trae el IPC y el ICL, calcula el próximo monto y crea un recordatorio 10 días antes. Ataca el sub-problema 1. Para Adriana. Reemplaza la planilla casera.

## Comparación
| Alternativa | Desirable | Feasible | Viable | Creencia más riesgosa |
|---|---|---|---|---|
| A1 | `unknown`: sin evidencia real; Rents ofrece portal de inquilinos gratis y no se sabe si se usa (`secondary`, research) | `to check with tech`; en contra pesan la Ley 25.326 y un proyecto sin equipo (brief) | `weak` (`secondary`): encaja con el cobro por unidad, pero el equivalente es gratis (Rents); creencia 4 `weakened` | Los inquilinos de los dueños que lo adoptan lo usan todos los meses (suben comprobantes, ven el aumento) |
| A2 | `unknown`: sin evidencia real; que la función exista gratis no dice si alguien la usa (`secondary`) | `to check with tech`; que existan calculadoras muestra que el cálculo tiene solución (`secondary`) | `weak` (`secondary`): es la función que el mercado da gratis; creencia 5 contradicha en parte | Los dueños pagan por unidad el cálculo y el aviso del aumento aunque los consigan gratis en Rents o en una calculadora |
| A3 | `unknown`: sin evidencia real ni `secondary` de un servicio parecido | `mixed`: una persona puede atenderlo a mano para pocos dueños (restricción de recursos, brief); para escalar hay que automatizar (`to check with tech`); no pide datos del inquilino, así que los datos personales a cuidar son los del dueño (Ley 25.326, brief) | `mixed` (`secondary` + `assumption`): cobro por unidad; con 46% de ajustes trimestrales (`secondary`) cada unidad pasa por al menos un aumento y tres pagos en 3 meses; el ancla es la inmobiliaria (4–6%, `secondary`) y no Rents gratis; el margen depende del trabajo manual (`assumption`) | Los dueños le confían los datos de ajuste de sus unidades a un tercero por WhatsApp y pagan por unidad para que les calcule y avise cada aumento y les lleve el estado de los pagos |
| A4 | `unknown`: sin evidencia real; 46% de los inquilinos del AMBA paga en efectivo, y eso limita el alcance (`secondary`, Encuesta Inquilina 2026) | `unknown`: falta saber si un particular puede tener sin costo un alias por unidad (bancos y billeteras) | `weak` (`assumption`): se arma una vez, no hay cobro por unidad ni nada activo a los 3 meses | Los inquilinos, y quienes pagan por ellos, usan el alias de la unidad y el concepto pedido sin que se lo recuerden cada mes |
| A5 | `unknown`: sin evidencia real | `to check with tech`: falta saber si puede traer el IPC y el ICL sola y disparar el recordatorio | `weak` (`assumption`): se copia una vez, sin cobro por unidad, y compite con opciones gratis | Un dueño que ya tiene su planilla la cambia por la planilla modelo y la sigue usando hasta el siguiente aumento |

## Decisión
El usuario eligió A3 (`asistente-whatsapp`) para testear el 2026-12-12, en línea con la recomendación.
- Es la única alternativa que encaja con el resultado de negocio sin competir contra algo gratis: como es un servicio delegado, el ancla de precio es la inmobiliaria.
- Se puede poner en marcha sin equipo.
- Su test coincide con el piloto concierge que la agenda del brief ya proponía para la creencia 2.

La recomendación cambiaría si los dueños reales no le dan los datos de sus alquileres a un tercero, si el trabajo manual por unidad no deja margen, o si aparece evidencia real de que los inquilinos usan un portal (eso traería de vuelta a A1).

## A testear
- A3: "Los dueños le confían los datos de ajuste de sus unidades a un tercero por WhatsApp y pagan por unidad para que les calcule y avise cada aumento y les lleve el estado de los pagos". Es la creencia que la mata: si no entregan los datos o no pagan, no hay servicio ni unidades pagas, y lo demás no importa. Diseñado como T1 en [solution-tests.md](solution-tests.md) (2026-12-14).

## Propuesta de valor: asistente-whatsapp
Escrita para Adriana Molina (primary).
- **Dolor que alivia:** aumentos aplicados tarde o mal calculados en una cartera donde cada contrato tiene su fórmula, meses sin poder confirmar un pago y discusiones por el monto. Todo esto viene de docs/product/personas/adriana-molina.md y es `synthetic`. Que haya más momentos de ajuste por contrato es `secondary` (46% trimestral, research).
- **Lo que gana:** se entera antes de la fecha, con el monto ya calculado y un mensaje listo para mandarle al inquilino. Cada mes sabe qué unidad pagó sin abrir el Excel. No depende de un familiar ni de acordarse.
- **Reemplaza:** el Excel, la calculadora, la memoria y al familiar que hace la cuenta, y es la alternativa a darle las unidades a una inmobiliaria. Cambiaría porque no tiene que cargar nada, no hay app nueva y el inquilino no tiene que entrar a ningún lado.
- **Lo que no hace, a propósito:** no tiene app ni portal; el inquilino no se registra; no cobra ni mueve plata; no le reclama deudas al inquilino en nombre del dueño; no gestiona arreglos, colocación, contratos nuevos ni impuestos; no lee el banco del dueño (le pregunta).

## Creencias
- [product] [value] La mayoría de los propietarios con 2 a 5 unidades en Argentina que administran solos tuvo en el último año al menos un error con costo (según la definición de arriba) y lo vive como un problema que quiere resolver, no como un costo normal de alquilar.
- [opportunity: errores-con-costo-del-alquiler] [viability] La mayoría de los errores con costo de los propietarios con 2 a 5 unidades en Argentina que administran solos ocurre en momentos que se repiten durante el contrato (cada aumento, cada mes de pago), y no solo al firmar o al terminar.
- [opportunity: errores-con-costo-del-alquiler] [value] Al menos la mitad de los propietarios con 2 a 5 unidades en Argentina que administran solos tiene en su cartera contratos con dos o más fórmulas o frecuencias de ajuste distintas.
- [feature: asistente-whatsapp] [value] Los propietarios con 2 a 5 unidades en Argentina que administran solos le mandan a un servicio por WhatsApp los datos de ajuste de sus unidades (cláusula de ajuste, fecha y monto actual) para que les calcule y avise cada aumento. (propuesta; la más riesgosa)
- [feature: asistente-whatsapp] [value] Los propietarios que reciben el aviso con el monto calculado antes de la fecha aplican el aumento en la fecha del contrato en la mayoría de los aumentos de sus primeros 3 meses. (propuesta)
- [feature: asistente-whatsapp] [viability] La mayoría de las unidades que entran al servicio con un precio por unidad siguen pagas y activas a los 3 meses. (propuesta; el precio se fija en /design-solution-tests)
- [feature: asistente-whatsapp] [feasibility] Una persona puede atender el aviso de aumentos y el control de pagos con menos de 20 minutos por unidad y por mes. (propuesta; el umbral es un supuesto a revisar en /design-solution-tests)

## Descartadas o aparcadas
- A1 `espacio-compartido`, parked: nada indica hoy que los inquilinos usen un portal (el de Rents existe gratis y no se conoce su uso). Vuelve con evidencia real de que los inquilinos entran y lo usan.
- A2 `aumento-avisado`, parked: es la función que el mercado da gratis. Vuelve si A3 funciona y hay que automatizarla, o con evidencia real de que los dueños pagarían por ella aunque exista gratis.
- A4 `cobro-por-unidad`, discarded como producto: no genera unidades pagas y no cubre el pago en efectivo (46%, `secondary`). Puede entrar dentro de A3 como consejo.
- A5 `plantilla-ajustes`, discarded como producto: no hay cobro por unidad y compite con opciones gratis. Puede servir más adelante como contenido para atraer dueños.

## Resultado
{Lo agrega /analyze-solution-tests.}
