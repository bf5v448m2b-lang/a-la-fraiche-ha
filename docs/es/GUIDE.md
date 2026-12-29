# Guía de uso

A la fresca cierra tus persianas antes de que el sol caliente demasiado la casa. También te dice cuándo abrir las ventanas para refrescarla.

![Los cinco pasos: instalar, responder al asistente, describir las habitaciones, observar, activar el control real](../images/es/parcours.svg)

## 1. Antes de empezar

- **Prueba tus persianas.** Ábrelas y ciérralas una a una desde Home Assistant. Su estado debe cambiar en la pantalla.
- **Ten a mano una cinta métrica y la brújula de tu teléfono.** Sirven para describir las ventanas.
- **Deja fuera lo que el viento pueda dañar**: toldos y venecianas exteriores.

¿Veranillo ya calienta tu casa? No instales A la fresca: Veranillo incluye la misma protección. El asistente te lo recuerda y te dice dónde encontrarla.

## 2. Responder al asistente: la casa

| Pregunta | Qué responder |
|---|---|
| Servicio meteorológico | Uno que dé previsiones **hora a hora**. El asistente lo comprueba |
| Temperatura máxima | La misma para toda la casa: 25 °C al principio |
| Termómetro exterior | Opcional. A la sombra; si no, marca una temperatura demasiado alta. Si deja de responder, lo sustituye el servicio meteorológico |
| Sensor de nubes | Opcional. Sin él, basta el servicio meteorológico |
| Aires acondicionados | Aparecen si tienes alguno. Después de usarlos, no se aconseja abrir durante 12 horas |
| Añadir una página en la barra lateral | Déjalo marcado: toda la casa queda resumida ahí |

## 3. Responder al asistente: las notificaciones

![Una noche de verano: la previsión a las 21:00, el mensaje para abrir a las 22:15, el de cerrar a las 7:00](../images/es/soiree.svg)

Los mensajes solo se envían cuando ventilar es útil.

- **Previsión de la noche**: te da las dos horas con antelación. Tú eliges cuándo recibirla, entre las 17:00 y las 23:00. Si hay que abrir antes, se envía 30 minutos antes de la hora de abrir.
- **Notificación para abrir**: se envía cuando de verdad hace más fresco fuera.
- **Notificación para cerrar**: se envía 30 minutos antes de la hora. Desaparece pasadas 2 horas.

Las dos últimas son a tu elección: desactivada, normal o urgente. Una notificación **urgente** se muestra incluso con un modo de concentración activado.

![Según la hora: las normales se desactivan por la noche y las urgentes llegan entonces como normales](../images/es/heures-notifications.svg)

En la página Ajustes de A la fresca, cada tipo tiene su interruptor:

- **Activadas** (campana naranja): recibes las notificaciones a cualquier hora.
- **Limitadas** (campana azul con una Z): se desactivan en las horas que se muestran debajo.

Al principio, ambas están limitadas de 23:00 a 7:00. Para las urgentes, hay dos ajustes más:

- El botón «+» añade una segunda franja, por ejemplo durante el trabajo.
- **Sustituirlas por normales**: activado al principio. Durante esas horas recibes el aviso igualmente, pero sin urgencia. Si lo apagas, no recibes nada.

## 4. Describir las habitaciones

Ve a **Ajustes, Dispositivos y servicios, A la fresca**. Elige **Añadir una habitación**, una vez por habitación.

| Pregunta | Qué responder |
|---|---|
| Nombre de la habitación | El que uses tú: «Salón», «Dormitorio» |
| Termómetro | A la sombra, lejos de un cristal, de un radiador y de un aparato que caliente |
| Área de Home Assistant | Déjalo vacío: se usa la que tenga el mismo nombre; si no, la del termómetro |
| Superficie | En m² |
| Inercia térmica | Ver más abajo |

### Elegir la inercia térmica

La inercia térmica indica si la habitación conserva mucho tiempo el calor o el frescor. Fíjate en lo que toca el aire de la habitación.

| Opción | Tu habitación |
|---|---|
| Ligera | Estructura de madera, buhardillas habitables, placas de yeso por todas partes, parqué sobre vigas |
| Media | Paredes aisladas por dentro, suelo de baldosa |
| Pesada | Paredes de piedra, ladrillo u hormigón sin aislante por dentro, losa gruesa |

¿Dudas? Elige «media».

## 5. Describir cada ventana

![Medir los cristales sin el marco y luego leer la orientación con la brújula, frente al cristal](../images/es/mesurer-fenetre.svg)

### Medir el cristal

Mide solo el vidrio, sin el marco: ancho × alto, en metros. Suma los cristales de una misma ventana. Un cristal de 50 cm por 120 cm mide 0,5 × 1,2 = 0,6 m².

Si solo tienes las dimensiones de la ventana con su marco, multiplica su superficie por 0,7.

### Averiguar la orientación

Dentro de la habitación, colócate frente a la ventana y mira hacia fuera, de frente. La dirección que marca la brújula es la orientación de la ventana. Aleja el teléfono del metal y de la persiana, que falsean la medición.

Sin brújula, abre un plano de tu calle con el norte arriba. Una ventana que da hacia la parte de abajo del plano mira al sur.

Elige una de las 8 direcciones, o indica los grados: norte 0, este 90, sur 180, oeste 270.

### En fachada o en el tejado

Elige «En el tejado» para una ventana inclinada. En verano recibe mucho más sol que una ventana de fachada.

### Obstáculo (opcional)

- **Casa o árboles enfrente**: rellena «Sol tapado por debajo de».
- **Balcón o alero**: rellena «Sol tapado por encima de».

El obstáculo se indica en grados sobre el horizonte. Una casa de enfrente cuyo tejado queda 4 m por encima del centro de tu ventana, a 10 m de distancia, tapa el sol por debajo de unos 22°. Déjalo vacío si no estás seguro.

### Controlar esta persiana

Desmarca esta casilla para una persiana que la integración no debe mover nunca. Aun así tiene en cuenta el sol que entra por esa ventana.

Una misma persiana puede cubrir varias ventanas de una habitación. Añádelas todas con esa persiana: solo habrá una decisión.

## 6. Observar unos días

Al principio, **Control real** está apagado: ninguna persiana se mueve. Abre **A la fresca** en la barra lateral.

![La página Ajustes: el estado y la última decisión, los ajustes principales y luego cada habitación](../images/es/page-reglages.svg)

Un día de sol, comprueba dos cosas:

- **La persiana se cerraría un poco antes de que el sol llegue al cristal.** Si no, corrige la orientación.
- **La máxima prevista se parece a la realidad**, con las persianas abiertas. Mejora con las mediciones.

## 7. Activar el control real

1. Desactiva las automatizaciones que ya cierran esas persianas por el sol.
2. Activa **Control real**, un día en que estés en casa.

Siempre puedes mover tú una persiana. Después, la integración no la toca durante 2 horas o más.

## 8. Mañana, noche y ausencia (opcional)

Estas funciones están en la página Ajustes de A la fresca, apagadas al principio. Actúan sobre las persianas controladas, organizadas por zonas, y en simulación mientras **Control real** esté apagado.

| Interruptor | Qué hace |
|---|---|
| **Apertura de la mañana** | Abre las persianas a la hora elegida, nunca antes de la salida del sol |
| **Volver a cerrar si hay demasiado sol** | Una persiana abierta a mano por la mañana se vuelve a cerrar una vez, pasados 20 minutos, si el sol calienta demasiado. Si la abres de nuevo, se queda abierta |
| **Cierre nocturno** | Cierra una vez por noche. Desfase ajustable, **antes** o **después** de la puesta de sol |
| **Solo si nadie ha pasado por casa** | Por la noche, cierra solo si, desde las 4:00, no se ha movido ninguna persiana a mano ni ha estado en casa ninguna de las personas elegidas |
| **Estoy ausente** | Mantiene cerradas las persianas de la zona de ausencia hasta tu vuelta. **Terminar en una fecha**: la ausencia termina sola el día y a la hora elegidos |

- Una persiana que has movido por la mañana no se abre por sí sola. Una persiana que el sol obligaría a cerrar enseguida se abre cuando el sol ya no da en la ventana.
- **Puertas de balcón o terraza:** si una persiana debe quedar abierta cuando sales, desmarca **Controlar esta persiana**. Nunca se cerrará.
- Una persiana cerrada deja pasar menos aire: tenlo presente las noches de ventilación.

| Zona | Sus persianas |
|---|---|
| **Zona de día** | Se abren por la mañana a la hora de la zona de día y se cierran por la noche |
| **Zona de noche** | Se abren a su propia hora y se cierran por la noche |
| **Zona de ausencia** | Cerradas durante toda la ausencia. Las demás siguen como siempre |

Al principio, las persianas de las habitaciones llamadas «dormitorio» están en la zona de noche, las demás en la zona de día, y todas en la zona de ausencia. Para cambiar las zonas o elegir las personas que se tienen en cuenta: **Configurar**, **Zonas de las persianas y ausencia**. Si eliges personas, se te considera ausente cuando todas llevan 30 minutos fuera de casa.

Si Veranillo ya controla tus persianas, deja estos interruptores apagados.

## En el día a día

![La página Ventilación: la próxima franja para abrir y luego el detalle de cada habitación](../images/es/page-aeration.svg)

Ventila cuando puedas. Si no abres, la protección con las persianas es la misma.

### Demasiado oscuro o demasiado caliente

- **¿Una persiana se cierra demasiado a menudo?** Sube la temperatura máxima un grado, o elige **Luz**.
- **¿La casa sigue demasiado caliente?** Baja la temperatura máxima, o elige **Frescor**.

### Todos los ajustes

| Ajuste | Efecto |
|---|---|
| **Protección solar** | Cierra y vuelve a abrir las persianas según el presupuesto de sol |
| **Prioridad** | **Luz**: cierra menos y tolera 1 °C por encima de tu límite. **Equilibrio**: la opción inicial. **Frescor**: apunta a 1 °C por debajo de tu límite |
| **Consejos de ventilación** | Desactiva o vuelve a activar todas las notificaciones de ventilación |
| **Anticiparse al calor intenso** | Mira las previsiones a 7 días en lugar de 48 horas, para ventilar desde las noches previas al calor |
| **Hora de la previsión** | 21:00 al principio |
| **Aislamiento nocturno** | Con tiempo frío, cierra por la noche y vuelve a abrir por la mañana. Apagado al principio |
| **No abrir antes de** | La hora antes de la cual no se abre ninguna persiana por la mañana |
| **No abrir los dormitorios antes de** | La misma, para los dormitorios. 9:00 al principio |

## Si hay algún problema

- **Una persiana no se mueve.** Lee el motivo que muestra la habitación y comprueba que **Control real** esté activado. Si la has movido tú, la integración no la toca durante 2 horas o más.
- **Aparece una reparación sobre una persiana.** No ha alcanzado el estado pedido tras dos intentos. Acciónala desde Home Assistant para comprobar el motor y la conexión.
- **Aparece una reparación sobre el servicio meteorológico.** Faltan las previsiones desde hace 3 horas. Revisa el servicio meteorológico. Sin previsiones no se cierra ninguna persiana nueva.
- **No se cierra nada aunque fuera hace buen tiempo y dentro hace calor.** Mira [Con tiempo frío](HOW_IT_WORKS.md#con-tiempo-frío).
