# Cómo se toman las decisiones

## El presupuesto de sol

Una habitación puede recibir cierta cantidad de sol antes de superar tu límite. Es su presupuesto. Es amplio cuando hace fresco y nulo durante una ola de calor.

![El presupuesto de sol: con las persianas abiertas la habitación supera el límite, con las persianas elegidas cerradas se queda por debajo](../images/es/budget-soleil.svg)

En cada cálculo, la integración:

1. prevé la temperatura de la habitación para las próximas 48 horas, con las persianas abiertas;
2. deja entrar el sol si no se supera el límite;
3. si se supera, simula el cierre de una persiana tras otra, empezando por la que evita más calor por cada hora de penumbra;
4. se detiene en cuanto ya no se supera el límite, o cuando cerrar más no aporta casi nada.

Mirar a dos días vista es importante. El calor acumulado hoy seguirá ahí mañana: la víspera de una ola de calor, la integración cierra antes de lo que pediría solo el día en curso.

## Qué entra en la previsión

- **El sol**: su posición, calculada para tu ubicación, la orientación de la ventana, su superficie, su inclinación y el obstáculo, si lo hay.
- **Las nubes**: el porcentaje previsto. Si tu servicio meteorológico no lo da, se deduce del tiempo anunciado.
- **El cristal**: un doble acristalamiento corriente deja pasar cerca del 60 % del sol. Con la persiana cerrada, entra cerca del 10 %.
- **El aire exterior**: las previsiones, corregidas con tu termómetro exterior durante las primeras horas.
- **La habitación**: su temperatura actual y lo que la integración ha aprendido de ella.

### Tus ventanas: nunca se suponen abiertas

La previsión se hace con las ventanas cerradas. Nadie ventila todas las noches, toda la noche y en cada habitación: la protección nunca cuenta con ello.

Si has ventilado, los termómetros lo muestran. El cálculo lo tiene en cuenta pasados 5 minutos, habitación por habitación, y el sol puede entrar más tiempo. Si después la habitación se calienta, la persiana se cierra.

## Con tiempo frío

Si la temperatura exterior prevista es inferior a 12 °C de media en 48 horas, no se cierra ninguna persiana por el sol. Cada rayo reduce la calefacción.

Esta regla no admite excepciones. Una habitación con mucho cristal puede superar su límite un día frío y soleado. Abre una ventana unos minutos o cierra tú la persiana: tu gesto se respeta.

## Cuando se anuncia un calor intenso

La protección apunta a 1 °C menos si la previsión anuncia, en los próximos tres días, un día a 30 °C, o dos a 25 °C seguidos de noches a 16 °C o más. Con la prioridad **Frescor** ya es así: no cambia nada.

## Cuando se mueve una persiana

La integración recalcula cada 5 minutos y con cada movimiento de una persiana.

| Situación | Decisión |
|---|---|
| El plan pide cerrar | Cierre 30 minutos antes de que llegue el sol |
| El sol ya no da en la ventana | Reapertura |
| Ya no hace falta cerrar y el sol sigue ahí | Reapertura si el cálculo lo confirma durante 60 minutos y quedan al menos 60 minutos de sol |
| El sol se ha puesto | Ninguna reapertura hasta la mañana, como pronto a la hora fijada en **No abrir antes de** |
| Mueves una persiana | La integración no la toca durante 2 horas |
| Vuelves a abrir una persiana que protegía la habitación | Se queda abierta hasta que el sol ya no dé en la ventana |

Sin la apertura de la mañana, la integración solo vuelve a abrir las persianas que ha cerrado ella. Si la cierras tú u otro sistema, se queda cerrada.

Para cuidar los motores, una persiana espera 20 minutos entre dos movimientos y se mueve como máximo 6 veces al día por orden de la integración.

## Cuando falta información

| Lo que falta | Lo que hace la integración |
|---|---|
| El termómetro de una habitación, que no responde o marca siempre lo mismo desde hace 6 horas | Toma la última medición de menos de 24 horas; si no, la media de las demás habitaciones; si no, una estimación según las previsiones. El motivo que se muestra lo indica |
| Las previsiones | Las últimas recibidas valen 6 horas. Después, ningún cierre nuevo. Una reparación aparece a las 3 horas |
| Una persiana no disponible o en movimiento | Espera |
| Una persiana que no obedece en 3 minutos | Un único nuevo intento y luego una reparación |

## Lo que aprende la integración

Al principio, estima cada habitación según su superficie y su inercia. Después, cada tres horas compara la temperatura medida con su previsión. Corrige tres valores:

- la velocidad a la que la habitación sigue la temperatura exterior;
- el calentamiento causado por el sol que entra;
- el calor aportado por los ocupantes y los aparatos.

Hacen falta unas semanas de tiempo templado o caluroso. Las mediciones más antiguas cuentan cada vez menos.

Si cambias una ventana, la superficie de la habitación o su inercia, el aprendizaje de esa habitación vuelve a empezar de cero.

## Lo que no aprende

- **Nada cuando la calefacción puede funcionar.** Si la media exterior en 24 horas es inferior a 14 °C, las mediciones se descartan.
- **Las ventanas abiertas.** Las mediciones tomadas cuando se aconseja ventilar se descartan, igual que cualquier variación demasiado alejada de la previsión. Una ventana poco abierta puede pasar inadvertida.
- **Tus costumbres.** No adivina tus horarios ni tus preferencias. El límite y la prioridad siguen siendo decisión tuya.
- **Tus medidas.** Una superficie o una orientación erróneas no se corrigen. La hora a la que el sol llega al cristal permite comprobarlas.
- **El aire acondicionado.** Indica tus aires acondicionados en **Configurar**: las mediciones tomadas mientras funcionan se descartan.

## Ventilar en el momento justo

Cerrar las persianas deja el calor fuera. Para evacuar el que ya ha entrado, hay que abrir las ventanas cuando el aire exterior está más fresco.

La integración aconseja abrir cuando se cumplen dos condiciones: la habitación está caliente o va a estarlo, y fuera hay al menos 2 °C menos. Aconseja cerrar cuando el aire exterior se vuelve casi tan caliente como la habitación.

### Ventilar de noche

La integración calcula una franja para toda la casa: desde la hora en que el aire exterior refresca una primera habitación hasta la hora en que la calentaría.

1. **La previsión, por la noche a las 21:00** (ajustable de 17:00 a 23:00), da la hora de apertura y la de cierre, incluso en plena noche. También dice cuánto se gana si abres al acostarte y cuánto se pierde si cierras a las 7:00. Si la noche es demasiado calurosa, aconseja mantener las ventanas cerradas.
2. **El aviso para abrir** se envía tras comprobarlo: dos lecturas separadas 10 minutos deben mostrar al menos 2 °C menos fuera. Sin termómetro exterior, se usa el dato del servicio meteorológico y hacen falta 3 °C.
3. **El aviso para cerrar** se envía 30 minutos antes del final, antes si el aire se calienta más deprisa de lo previsto.

Tú eliges las horas en que estas notificaciones se desactivan. Tras una hora de retraso, un mensaje dice «Todavía no». Una franja que empieza antes de la previsión se anuncia con 30 minutos de antelación. Si una hora cambia al menos 30 minutos dentro de la hora siguiente a la previsión, recibes una sola corrección.

Una habitación que no ventilas durante cuatro noches aconsejadas seguidas ya no cuenta para calcular las horas ni se menciona. Vuelve en cuanto sus mediciones muestran una ventilación.

### Anticiparse al calor intenso

La ventilación mira las previsiones a 7 días, si tu servicio meteorológico las da. Cuando una habitación va a superar tu límite dentro de varios días, la integración calcula cuánto frescor de esta noche le quedará. Si queda al menos 0,5 °C, aconseja ventilar desde ya y lo dice.

Una casa pesada puede ventilarse varias noches antes. Una casa ligera ya habría perdido ese frescor: la página anuncia el calor y dice que es demasiado pronto.

Con **Anticiparse al calor intenso** apagado, la ventilación mira 48 horas, como las persianas.

**Aire acondicionado.** No se aconseja abrir mientras funciona, ni durante las 12 horas siguientes. Si habías recibido horas de ventilación, un mensaje te dice que mantengas las ventanas cerradas.

Se señalan la lluvia, la tormenta y el viento fuerte anunciados. El ruido y el riesgo de intrusión quedan a tu criterio.

## Mañana, noche y ausencia

Funciones opcionales. Mañana y noche: zonas de día y de noche. La ausencia va antes que el resto, y luego se respetan tus gestos durante 2 horas.

| Función | Regla |
|---|---|
| Mañana | Una vez al día, en las 2 horas siguientes a la hora elegida, si ya ha salido el sol. No si has movido esa persiana desde las 4:00 |
| Noche | Una vez al día, en las 2 horas siguientes a la hora de cierre. Una persiana cerrada para la noche no se vuelve a abrir antes del día siguiente |
| Ausencia | Las persianas de la zona de ausencia se cierran. A la vuelta, las que cerró se vuelven a abrir, de día y después de la hora elegida |

Mover una persiana desde Home Assistant no cuenta como haber pasado por casa.

Una persona cuya ubicación se desconoce cuenta como presente.

## El aislamiento nocturno

Esta función está apagada al principio. Cuando la media prevista es inferior a 12 °C, cierra las persianas 30 minutos después de la puesta de sol para conservar el calor. Las vuelve a abrir al amanecer, como pronto a la hora que hayas elegido. Solo abre lo que ha cerrado ella.

## Con Veranillo

Las dos integraciones se avisan de sus órdenes. Si una mueve una persiana, la otra no lo confunde con un gesto tuyo.

Cuando **Control real** está activado aquí, Veranillo deja de proteger esas persianas del sol. Veranillo gestiona la mañana, la noche y las ausencias: no actives esas funciones aquí.

## Lo que queda fuera de su alcance

- Los toldos, las venecianas exteriores y todo lo que el viento pueda dañar.
- Las posiciones intermedias: una persiana a medio cerrar ofrece más resistencia al viento.
- Los escenarios de la vida diaria: despertar, cine, salida de vacaciones programada.
- El control del aire acondicionado y de los ventiladores.
