---
created: 2026-12-10 21:55
source: survey
provenance: synthetic (respuestas de ensayo generadas para practicar; no son personas reales)
survey: docs/product/evidence/surveys/2026-12-09-2049-errores-con-costo-del-alquiler.md
results: notas/ensayo/encuestas/respuestas_encuesta.csv
n: 40 respuestas · 36 calificadas (28 núcleo · 4 mixto · 4 borde) · 4 descalificadas
opportunity: errores-con-costo-del-alquiler
---

# Análisis de la encuesta de ensayo: errores con costo en el alquiler

> **Datos sintéticos.** Las respuestas son de ensayo (fechas simuladas hasta 2027-01-08). Sirven para practicar el análisis y probar la regla de decisión, no como evidencia: nada de este archivo confirma ni contradice creencias del overview.

## Denominador y límites

| Canal | Alcance (del diseño) | Respuestas | Calificadas (no borde) | Borde | Descalificadas |
|---|---|---|---|---|---|
| Red personal | menos de 10 | 8 | 7 | 1 | 0 |
| Referidos | unknown | 9 | 7 | 1 | 1 (1 unidad) |
| FB ALQUILER DUEÑO DIRECTO | unknown | 17 | 14 | 1 | 2 (no alquila; 6 o más) |
| Offline (consorcios, contadores) | no figura en la tabla | 6 | 4 | 1 | 1 (inmobiliaria en todas) |
| **Total** | | **40** | **32** | **4** | **4** |

- **Tasa de respuesta:** solo calculable en la red personal: 8 respuestas sobre menos de 10 contactos, o sea casi toda la red. Referidos y Facebook tienen alcance `unknown`.
- **Objetivos del diseño:** 20 calificadas → 32 (sin contar borde). 8 opt-ins válidos → 13 con contacto. Superados los dos.
- **Por segmento, todo es direccional:** el núcleo tiene 28 (menos de 30); mixto y borde tienen 4 cada uno, así que son anécdotas. Las cifras van como "x de n", nunca como porcentaje del segmento.
- **Dos partes del diseño no se completaron:** el canal offline se sumó sin link registrado en la tabla de Distribución, y faltan las fechas de publicación por canal.
- **Calidad:** 2 parciales. R010 corta antes de Q5; R022 (mixto) responde Q5 y corta antes de Q6. Se usan donde respondieron. R018 marcó "Sí, una vez" en las cinco filas en 105 s y en Q7 escribió "un desastre todo": parece respuesta en piloto automático (se testea abajo). R030 marca Rents en Q1 y "No, nunca busqué" en Q6, una contradicción que la encuesta no permite resolver.
- **Sesgo esperado y visible:** el canal offline trajo 4 de los 5 dueños de 65 o más. Sin ese canal, la edad mayor casi no aparecía.

## G1. Frecuencia de errores con costo (Q5, Q7)

**Lo que creíamos (creencia 1, primera mitad):** la mayoría del segmento tuvo al menos un error con costo en los últimos 12 meses.

**Regla fijada antes de publicar:** base = calificadas sin borde que respondieron Q5 (n = 31). "Sí" en al menos una de las filas a a d: 16 o más (la mitad) → sigo; 10 o menos (menos de 1 de cada 3) → reencuadro; entre 11 y 15 → sigo, y lo resuelven las entrevistas.

**Resultado: 14 de 31 → banda del medio. Sigo con la oportunidad y lo resuelven las entrevistas.**

| Fila de Q5 (n = 31) | Sí, una vez | Sí, 2+ | No | No me acuerdo | No aplica |
|---|---|---|---|---|---|
| a. Aumento cobrado tarde o no cobrado | 4 | 3 | 21 | 3 | – |
| b. Monto aclarado en 3+ mensajes | 4 | 4 | 22 | 1 | – |
| c. Mes sin confirmar si estaba pago | 4 | 3 | 22 | 2 | – |
| d. Servicios o expensas impagos al terminar | 5 | 0 | 9 | 1 | 16 |
| e. Mes con 2+ horas en un tema (no cuenta sola) | 6 | 6 | 18 | 1 | – |

**Qué tan firme es el 14 de 31.** El resultado queda en la banda del medio, pero cerca del borde, y se mueve según tres decisiones que la regla no fijó:

| Variante | Resultado | Banda |
|---|---|---|
| Regla tal cual | 14 de 31 | medio |
| Sin los 3 que solo marcan "No me acuerdo" en las filas a a d (R013, R026, R029) | 14 de 28 | la mitad: sigo |
| Sin R018 (posible piloto automático) | 13 de 30 | medio |
| Sin el canal Facebook | 6 de 17 | medio, al borde de reencuadrar |
| Solo Facebook | 8 de 14 | más de la mitad |
| Solo núcleo (sin mixto) | 12 de 27 | medio |

Ninguna variante lleva a reencuadrar. La decisión no cambia, pero que el problema exista depende mucho de qué canal se mire (ver abajo).

**Cortes (todos direccionales):**

- **Por canal:** Facebook 8 de 14 · referidos 3 de 7 · red 2 de 6 · offline 1 de 4. El diseño anticipaba esta diferencia: el grupo de Facebook sobre-representa a quien tiene un conflicto activo, y la red personal tiende a sub-reportar. Es primero un hallazgo sobre la muestra y recién después sobre el segmento.
- **Por edad:** menos de 35: 3 de 3 · 35 a 49: 4 de 10 · 50 a 64: 5 de 11 · 65 o más: 1 de 5. Los de 65 o más concentran los "No me acuerdo" (3 de 5) y los "No sé" sobre fórmulas. Un "no" de ese grupo puede significar "no lo detecté" y no "no me pasó". **Para entrevistas.**
- **Por cantidad de unidades:** 2: 4 de 12 · 3: 5 de 11 · 4: 4 de 5 · 5: 1 de 3. Más unidades, más casos, como era de esperar. Este corte se mezcla con el de G2, porque más unidades también significa más fórmulas.
- **Q2 × fila c: el corte más marcado de la encuesta.** Los que cobran transferencias desde cuentas que no son del inquilino marcaron "Sí" en c **6 de 6**. El resto: 1 de 25. El efectivo solo no muestra lo mismo (3 de 10, con 2 "No me acuerdo").

**Q7: los casos que contaron** (13 respuestas, 1 de borde; un caso puede caer en dos temas):

| Tema | Menciones | Costo que aparece | Cita |
|---|---|---|---|
| No saber si pagó o quién pagó (transferencias de terceros, efectivo, pago a otro familiar) | 6 (R003, R007, R017, R027, R035, R025-borde) | Días de duda (2 a 10), reclamar algo ya pagado, una deuda que no se sabe calcular | "no sabia si una transferencia de un tal R. Gomez era de mi inquilino, era el cuñado. Dos dias para saberlo" (R017) |
| Aumento mal aplicado o tarde por la fórmula | 3 (R003, R015, R033) | Devolver $52.000 más una semana de discusión; atrasos que no se pudieron cobrar | "Tenia anotado un contrato como anual y era cada 4 meses, me di cuenta en el segundo ajuste. No pude cobrar para atras" (R033) |
| Tiempo de cálculo con varias fórmulas, sin error | 2 (R009, R038) | Una tarde por cada ajuste que coincide | "No es que me equivoque, es el tiempo." (R009) |
| Discusión por arreglos | 2 (R023, R037) | 10 días de idas y vueltas; 9 mensajes | "9 mensajes y al final mitad y mitad" (R037) |
| Expensas impagas al irse | 1 (R038) | ~$140.000 | "dejo 2 meses de expensas, unos 140 mil" (R038) |
| Sin información | 1 (R018) | – | "un desastre todo" |

Los costos en plata que se mencionan van de $52.000 a $140.000 por episodio, más atrasos que no se recuperaron. El costo que más se repite es el tiempo y la relación con el inquilino ("quede re mal", R007), no la plata.

**Decisión:** se sigue. Las entrevistas tienen que resolver dos cosas que la encuesta no puede contestar. Primero, la segunda mitad de la creencia 1: si lo viven como un problema o como un costo normal de alquilar. Segundo, si el "no" de los dueños mayores y con papel es ausencia del problema o falta de detección.

## G2. Fórmulas de ajuste en la cartera (Q3, Q4)

**Lo que creíamos (creencia 6):** al menos la mitad tiene contratos con dos o más fórmulas o frecuencias de ajuste.

**Lo que muestran los datos:** **22 de 32** (sin borde, con Q3 respondida) marcan dos o más opciones en Q3 o en Q4. Es una cota mínima: los 3 que respondieron "No sé, tendría que fijarme" (todos de 65 o más) cuentan como una sola fórmula. El resultado depende menos del canal que G1: Facebook 11 de 14 · red 5 de 7 · referidos 4 de 7 · offline 2 de 4.

- Q3: ICL 20 · IPC 20 · montos fijos 7 · dólares 5 · no sé 3 · sin actualización definida 2 · otro índice (CAC) 1.
- Q4: anual 23 · semestral 11 · trimestral 10 · cuatrimestral 8 · no sé 2.

**Cruce con Q5, del plan de análisis:**

| Esquema | Algún "Sí" en a a d | Solo la fila a (aumentos) |
|---|---|---|
| 2+ fórmulas o frecuencias | 12 de 21 | 6 de 21 |
| Una sola | 2 de 10 | 1 de 10 |
| Algún contrato con IPC | 11 de 19 | **7 de 19** |
| Sin IPC | 3 de 12 | **0 de 12** |
| Algún contrato trimestral | 6 de 10 | 5 de 10 |
| Solo anual | 1 de 8 | – |

Los errores en los aumentos (fila a) aparecen casi solo en carteras con IPC o con ajustes frecuentes. Ojo: esto se mezcla con la cantidad de unidades. Una cartera más grande tiene más fórmulas y más ocasiones de equivocarse, y con este n no se pueden separar los dos efectos.

**Decisión:** el "por qué ahora" se sostiene como foto de hoy. Si sigue valiendo después de 2026 lo deciden las fuentes regulatorias y las series históricas, no la encuesta (plan de análisis). Si hubiera que elegir un sub-problema de aumentos, los datos apuntan a IPC y ajustes trimestrales, no a ICL anual.

## G4. Alternativa actual (Q1, Q6)

**Lo que creíamos:** la competencia real es el workaround, no una herramienta. La creencia 8 se escucha como señal.

**Q1, con qué llevan el control (n = 32, opción múltiple):** planilla 19 · WhatsApp 11 · cuaderno 8 · notas del celular 6 · app 2 (las dos, Rents) · otro 2 (el contador, una carpeta de recibos) · en la cabeza 1. El workaround domina: solo 2 de 32 mencionan una app, y una de esas dos es la respuesta contradictoria de R030.

**Q1 × Q5:** planilla 6 de 16 · papel o en la cabeza 3 de 8 · solo celular o WhatsApp 4 de 5 · app 1 de 2. No hay un patrón que se sostenga con este n. Según la condición que puso el diseño ("si no se usa en ese cruce, sobra"), **Q1 no aportó a la decisión** más allá de describir el workaround. Candidata a recortar en una próxima ronda.

**Q6, si buscaron o probaron una herramienta (n = 30):** nunca buscó 17 · buscó y no probó 6 · probó y la dejó 4 · usa una hoy 1 · otro 2 ("creo que mi hijo bajo algo", "mi hijo me armo una planilla con alertas").

- Q6 × Q5: los que buscaron sin probar tuvieron más casos (4 de 6) que los que nunca buscaron (5 de 17). Va en línea con que el dolor empuja a buscar, pero hay **5 dueños que tuvieron el problema y nunca buscaron nada** (R007, R012, R018, R033, R035): el grupo que más puede contradecir la segunda mitad de la creencia 1.
- Señal para la creencia 8, sin preguntar el motivo: 4 probaron y dejaron. El único motivo que apareció solo es "los inquilinos no subian nada y la abandone" (R017), que coincide con una de las causas que plantea la creencia: el inquilino no la usa.
- El "hijo" aparece dos veces como quien instala o arma la herramienta. Es una pista sobre quién decide en los dueños mayores. **Para entrevistas.**

**Decisión:** se confirma la competencia como workaround (planilla más WhatsApp). Los grupos de Q6 quedan armados para una ronda sobre herramientas, si la creencia 1 se sostiene.

## Borde y mixto (aparte, anecdóticos)

- **Borde (4, administran para un familiar):** 3 de 4 marcan algún "Sí" de a a d. El caso de R025 es distinto del resto: el error viene de la coordinación con el dueño, no con el inquilino ("el cobra uno en mano y no me avisa"). Es un problema de tres partes que el producto no contempla hoy.
- **Mixto (4, con inmobiliaria en algunas unidades):** 2 de 4. Los dos casos de Q7 son de tiempo con varias fórmulas (R009) y de expensas al final (R038).

## Insights, por impacto

1. **El pago que no se puede atribuir es el error más concentrado y el más fácil de detectar.** Fila c: 6 de 6 entre quienes cobran transferencias de terceros, contra 1 de 25 en el resto. Es el tema más frecuente de Q7 (5 de 12 casos del núcleo y mixto). Tiene un disparador observable (Q2) para segmentar o calificar. *Por qué, para entrevistas:* ¿cómo resuelven hoy quién pagó y qué les cuesta con el inquilino?
2. **El error con costo existe, pero que sea "la mayoría" depende del canal.** 14 de 31 en total: 8 de 14 en Facebook y 6 de 17 en el resto. La oportunidad sigue, pero no se puede afirmar que sea mayoritaria en el segmento. *Por qué:* ¿Facebook atrae a quien tiene el problema o la red personal lo sub-reporta?
3. **Los errores en aumentos se concentran en IPC y en ajustes frecuentes** (fila a: 7 de 19 con IPC, 0 de 12 sin IPC). Esto prioriza dentro de los aumentos y va en contra de tratarlos todos por igual. Falta separarlo del tamaño de la cartera.
4. **En los dueños mayores, el "no" puede ser falta de detección.** Los de 65 o más concentran "No me acuerdo" y "No sé" (fórmulas). Si no lo detectan, la encuesta sub-mide justo al segmento de contraste que pedía el brief. *Para entrevistas*, por teléfono.
5. **Una parte del costo es tiempo y no error** (R009, R038, y la fila e con 12 de 31). Refuerza el caso de varias fórmulas, aunque no cuenta para la regla.

## Pool de reclutamiento

Opt-ins válidos: "Sí" en R2, "No" en R1, sin borde y fuera de la exclusión por "Uso una hoy" sin "Sí" en Q5. Son **14**, y 13 dejaron contacto (R038 no). Los contactos quedan en el CSV y no se copian acá (Ley 25.326). Van en el orden de prioridad de la guía, que pone primero a quienes pueden contradecir:

| Prioridad (guía) | Respondente | Q5 a-d | Q6 | Edad · zona | Por qué |
|---|---|---|---|---|---|
| 1. Error y nunca buscó | R033 | a 2+, b | nunca | 50-64 · Córdoba | Fórmula mal anotada, atraso no recuperado. Interior |
| 1 | R035 | c 2+ | nunca | 65+ · Tucumán | Efectivo a través de la vecina. Mayor, interior, canal offline |
| 1 | R007 | c 2+ | nunca | 50-64 · Lomas | Reclamó un mes ya pagado. Efectivo y terceros |
| 3. Sin aumentos, sí b o c (contradice 5) | R017 | b 2+, c | probó y dejó | 35-49 · Rosario | Pago del cuñado. La app se cayó porque el inquilino no la usaba (señal de la creencia 8) |
| 3 | R037 | b | probó y dejó | <35 · Mendoza | Discusión por un arreglo |
| 3 | R020 | b | usa Rents | 50-64 · Avellaneda | El único que usa una herramienta hoy y aun así tuvo un caso |
| Contradice la creencia 1 (solo e, o nada) | R001 | – (solo e) | nunca | 50-64 · CABA | Planilla y WhatsApp, sin casos |
| Contradice 1 | R023 | – (solo e) | probó y dejó | 35-49 · Tigre | Su caso es un arreglo, no un problema de control |
| Contradice 1 (mixto) | R009 | – (solo e) | probó y dejó | 35-49 · CABA | "No es que me equivoque, es el tiempo" |
| Sin determinar | R029 | no me acuerdo | nunca | 65+ · CABA | Papel y efectivo. Prueba la hipótesis de falta de detección. Teléfono a través de la hija |
| 5. Confirma | R027 | a 2+, b 2+, c 2+, d | buscó | 35-49 · Lanús | Deuda que no sabe calcular (~$100.000) |
| 5 | R015 | a 2+, b 2+, d | buscó | 35-49 · Ituzaingó | IPC mal aplicado, devolvió $52.000 |
| Confirma | R003 | a, c | buscó | 35-49 · CABA | Pago del hermano y aumento tarde |

- Falta el grupo 2 (solo d, que contradice la creencia 2): el único que encaja es R038, sin contacto.
- La guía pide variedad. Con los 8 primeros de la tabla hay 4 del interior, uno de 65 o más (R035; R029 sería el segundo) y carteras de una y de varias fórmulas.

## Contra las creencias del overview

Los datos son sintéticos, así que no se anota nada en `overview.md`. Con datos reales, esto **sería**:

- Creencia 1 (primera mitad): resultado en la banda del medio. Con muestra chica y autoseleccionada, la propuesta sería "prometedora para conversar", no `confirmed`.
- Creencia 6: 22 de 32. Candidata a `confirmed` con reserva, porque es direccional.
- Creencia 2: aparecen errores recurrentes (filas a y c) igual o más que de final de contrato (d). Es solo una señal.
- Creencia 5: los pagos que no se pueden atribuir pesan tanto como los aumentos. Candidata a `weakened`.
