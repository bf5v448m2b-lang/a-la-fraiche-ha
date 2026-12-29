# A la fresca (À la fraîche) para Home Assistant: persianas contra el calor y cuándo ventilar

[English](../../README.md) · [Français](../../README.fr.md) · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · [Italiano](../it/README.md) · **Español** · [Polski](../pl/README.md)

<img src="../../custom_components/a_la_fraiche/brand/icon.png" width="128" alt="Icono: persianas cerradas de día, ventana abierta de noche">

**Tus persianas dejan entrar el sol cuando conviene y lo frenan cuando la habitación va a calentarse demasiado.**

La integración prevé la temperatura de cada habitación para las próximas 48 horas. Tiene en cuenta el tiempo, el sol en cada ventana y el calor ya acumulado. Por debajo de tu límite, las persianas se quedan abiertas. Si el límite se va a superar, cierra las persianas necesarias antes de que llegue el sol. Las vuelve a abrir cuando ha pasado.

![El presupuesto de sol: con las persianas abiertas la habitación supera el límite, con las persianas elegidas cerradas se queda por debajo](../images/es/budget-soleil.svg)

- **Sin estaciones que ajustar.** Con tiempo frío, el sol entra siempre.
- **Tus gestos van primero.** Si mueves una persiana, la integración no la toca durante al menos 2 horas.
- **Mañana, noche y ausencia**, a tu elección: abrir a tu hora, cerrar después de la puesta de sol, dejar cerrado cuando no estás.
- **Cada decisión se explica**, en tu idioma, con la temperatura prevista.
- **De qué hora a qué hora ventilar.** Las noches en que conviene, a la hora que elijas, una previsión te da la hora de abrir y la de cerrar. Después, unas notificaciones te avisan en el momento justo, según las mediciones. La protección nunca cuenta con que ventiles.

## Lo que necesitas

- Home Assistant 2026.12 o posterior.
- Persianas enrollables o contraventanas motorizadas, visibles en Home Assistant.
- Un servicio meteorológico que dé previsiones hora a hora.
- Un termómetro por habitación, preferiblemente.
- La superficie de los cristales y su orientación: [la guía](GUIDE.md) explica cómo averiguarlas.

## Instalar

[![Abrir este repositorio en el Marketplace de tu Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bf5v448m2b-lang&repository=a-la-fraiche-ha&category=integration)

1. En **Ajustes, Marketplace**, añade el repositorio desde un enlace: `https://github.com/bf5v448m2b-lang/a-la-fraiche-ha`.
2. Instala «Cool Spell (À la fraîche)» y reinicia si Home Assistant lo pide.
3. Añádela en **Ajustes, Dispositivos y servicios**.

¿[Veranillo](https://github.com/bf5v448m2b-lang/redoux-ha) ya calienta tu casa? No instales también A la fresca: incluye la misma protección.

## Los primeros días: simulación

Al principio, ninguna persiana se mueve. La página **A la fresca**, en la barra lateral, muestra para cada habitación lo que haría la integración. Cuando las decisiones te parezcan acertadas, activa **Control real**.

## Límites

- **Persianas solo abiertas o cerradas.** Sin posiciones intermedias, por el viento.
- **Los toldos, las venecianas exteriores y todo lo que el viento pueda dañar quedan fuera.** La integración no vigila el viento.
- Reduce el calor que entra. Durante una ola de calor larga, el límite puede superarse aunque las persianas estén cerradas.
- Versión beta: todavía no ha pasado un verano completo en control real.

## Preguntas frecuentes

**¿Cómo cierro las persianas automáticamente cuando hace calor?**
Describe tus ventanas en el asistente. La integración calcula cuándo llega el sol a cada cristal. Cierra antes, solo si la habitación va a superar tu límite.

**¿Qué diferencia hay con una automatización que sigue el sol?**
Una automatización cierra en cuanto el sol da en la fachada. Aquí decide la temperatura prevista: en un día suave, la luz entra.

**¿Cuándo abrir las ventanas de noche para refrescar la casa?**
Un mensaje da la hora de abrir y la de cerrar, comprobadas con tus termómetros.

**¿Hace falta una cuenta o un servicio en línea?**
No. Todo se calcula en tu casa, dentro de Home Assistant.

## Documentación

- [La guía ilustrada](GUIDE.md): instalar, ajustar las notificaciones, describir las ventanas, usar las páginas.
- [Cómo funciona](HOW_IT_WORKS.md): cómo se toman las decisiones.
- [El registro de versiones](../../CHANGELOG.md).

## Licencia

[MIT](../../LICENSE): libre de usarla, modificarla y compartirla. Se ofrece sin garantía.
