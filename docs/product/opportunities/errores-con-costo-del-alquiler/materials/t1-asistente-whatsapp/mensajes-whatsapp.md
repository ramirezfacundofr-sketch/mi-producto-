# T1 · Mensajes por WhatsApp

Material del test T1 de [solution-tests.md](../../solution-tests.md). Se manda uno por uno, desde un WhatsApp personal, **después** de la entrevista (si la hubo) y solo a quien dio permiso para recibir una oferta (R4 de la encuesta, el pedido al cerrar la entrevista, o el mensaje de contacto directo).

Lo que va entre `{llaves}` se completa antes de mandar. Antes de la primera oferta:
- [ ] `{ALIAS O LINK DE PAGO}` cargado.
- [ ] Resuelto cómo se factura si alguien pide comprobante (pendiente del diseño).
- [ ] `{dónde se guardan}`, `{quién más los ve}` y `{días}` de la nota de datos completos.
- [ ] `{nombre}`, `{empresa o monotributo}`, `{cómo se factura}` de la nota de datos completos (agregados después del ensayo del 2026-12-14).
- [ ] Definida la respuesta para cuando el índice sale tarde (ver Respuestas preparadas).

Orden: **0 → 1 + 2 juntos → (3 solo si hace falta) → 4 a quien completó datos y pago**. Cada paso se anota en la [planilla](planilla-registro.md).

---

## 0. Antes del precio (la pregunta del ancla "gratis")

> Hola {nombre}! Te escribo por la encuesta de alquileres 👋 Me dijiste que te avisara si armaba algo para llevar los aumentos y los pagos. Antes de contarte, una pregunta rápida: ¿conocés alguna app o herramienta gratis para eso?

Se anota la respuesta tal cual (sí / no / no contestó) y se manda la oferta cuando contesta, o al día siguiente si no contestó. No se comenta ni se compara con lo que diga.

---

## 1. La oferta

> Gracias! Te cuento lo que armé.
>
> Te llevo los aumentos y los pagos de tus alquileres, todo por acá:
> • Unos días antes de cada aumento te mando el monto nuevo, calculado con el índice de tu contrato, y un mensaje listo para reenviarle al inquilino, con el cálculo paso a paso para que lo pueda chequear.
> • Una vez por mes te pregunto si entró el pago de cada unidad y te llevo el estado.
> • No cargás nada: me mandás tres datos de cada alquiler y el alta la hago yo.
>
> Lo que no hago: no hay app ni nada para instalar, el inquilino no tiene que hacer nada, no cobro ni toco la plata del alquiler, no le reclamo al inquilino en tu nombre y no me ocupo de arreglos, contratos nuevos ni impuestos. Tampoco miro tu banco: te pregunto.
>
> Cuesta el 2,5% del alquiler, por unidad y por mes. Con tu alquiler de ${alquiler}, son ${monto} por mes por unidad. Una inmobiliaria cobra entre 4% y 6%. Sin permanencia: lo dejás cuando quieras.
>
> Si te sirve, en los próximos 7 días (hasta el {fecha límite}):
> 1. Mandame, de cada unidad que quieras sumar: la cláusula de ajuste (una foto tapando nombres y DNI, o escrita), la fecha de inicio o del último ajuste y cuánto cobrás hoy. No necesito el contrato ni datos del inquilino.
> 2. Transferí el primer mes de esas unidades a {ALIAS O LINK DE PAGO}.
>
> Podés empezar con una sola unidad y sumar las otras cuando quieras.
>
> Y si no te sirve, decime nomás, me ayuda igual 🙂

**Si no se sabe cuánto cobra**, la línea del precio va así:
> Cuesta el 2,5% del alquiler, por unidad y por mes: con un alquiler de $600.000, son $15.000 por mes por unidad.

`{fecha límite}` = fecha de envío + 7 días corridos. Ese día cuenta completo.

---

## 2. Nota de datos personales (va pegada a la oferta)

> Sobre lo que me mandes, para que sepas:
> • Soy {nombre}{, con {empresa o monotributo}}. Si necesitás factura, {cómo se factura}.
> • No te pido datos del inquilino. Si me llegan en una foto, no los uso y borro la foto.
> • Los uso solo para calcularte los aumentos y llevarte los pagos. No se los paso a nadie.
> • Los guardo en {dónde se guardan} y los veo solo yo{, y quién más los ve}.
> • Al inquilino no le escribo nunca.
> • Si querés que los borre, me escribís "borrar" y en {días} días no queda nada, ni las fotos ni los datos. Si los mandás y al final no seguís, los borro igual.
> • Lo único que me queda son totales de todos los que usaron el servicio (por ejemplo, cuántas unidades siguieron), sin nada que diga que sos vos.

---

## 3. Recordatorio (uno solo, día 3 o 4)

Solo a quien no hizo nada: no contestó la oferta, no mandó datos y no pagó. A quien contestó, mandó algo o dijo que no, no se le manda. No hay un segundo recordatorio.

> Hola {nombre}! Último mensaje sobre esto, prometido: lo de los aumentos y los pagos sigue en pie hasta el {fecha límite}. Si no es para vos, todo bien 🙂

---

## 4. Resumen del alta (solo a quien mandó los datos completos y pagó)

Se manda dentro de las 24 horas de tener las dos cosas, **nunca antes del pago**, para no cambiar lo que mide T1. Solo van las unidades completas y pagas.

> Listo {nombre}, recibí el pago y los datos. Así quedó cargado:
>
> {Unidad 1}
> • Índice: {índice}
> • Se ajusta cada: {frecuencia}
> • Alquiler actual: ${monto actual}
> • Próximo aumento: {fecha}
>
> ¿Está bien así o hay que corregir algo?

Se repite el bloque por cada unidad, con el nombre que le puso el dueño. En la planilla, `fecha_resumen` y `resultado_resumen`: tiene 72 horas para contestar. Si no contesta, queda `no-confirmó`; se le puede volver a preguntar, porque hace falta su confirmación antes del primer aviso, pero ese valor no se cambia. No se le pregunta qué le pareció.

---

## Respuestas preparadas (no se mandan solas, solo si preguntan)

**Si el índice sale tarde:**
> {qué hacés si el índice no salió a tiempo para la fecha del aumento}

---

## Contacto directo (solo si con el opt-in no se llega a 10)

Para dueños de avisos "dueño directo" (Zonaprop, Argenprop, Mercado Libre) o del grupo ALQUILER DUEÑO DIRECTO, con permiso del admin. Pide el permiso para la oferta y hace el screening antes de mostrarla.

> Hola! Vi tu {aviso / publicación} en {lugar}. Estoy armando un servicio para dueños que alquilan sin inmobiliaria: te llevo los aumentos y los pagos por WhatsApp. Es pago. ¿Te hago 4 preguntas cortas y, si te sirve, te cuento?

Si dice que sí, las preguntas (las del screening de la encuesta):
1. Las unidades que alquilás (alquiler tradicional, no temporario), ¿son tuyas o de un familiar que administrás vos?
2. ¿Cuántas tenés alquiladas hoy?
3. ¿Quién se ocupa del día a día: vos, una inmobiliaria, o una mezcla?
4. ¿Trabajás en una inmobiliaria, en administración de propiedades o en software para alquileres?

Sigue a la oferta solo si: son suyas, tiene de 2 a 5, las administra él o ella (en todas o en algunas) y no trabaja en el rubro. Si sigue, va el mensaje 0 sin la primera línea ("Me dijiste que te avisara…").
