# Posicionamiento de Tablao Flamenco Portátil

## Situación comprobada

El dominio https://tablaoflamencoportatil.com/ todavía muestra el texto inicial de WordPress. En la portada inspeccionada no se encontraron título H1, descripción ni datos estructurados. La sesión estaba autenticada, por lo que habrá que comprobar de nuevo la vista pública sin sesión al publicar. El diseño trabajado está en GitHub Pages; eso no sustituye publicar en el dominio definitivo.

No se ha cambiado Hostinger, WordPress, DNS ni ninguna cuenta de buscadores.

## Preparado

- Texto de presentación que identifica el producto: tablaos y tablados flamencos portátiles, con fabricación artesanal y contacto directo con Richard.
- Títulos y descripciones específicos en español, inglés y francés.
- Una FAQ que explica qué es un tablao portátil, con sinónimos útiles y la diferencia frente a reservar un espectáculo. Se mantienen los datos, precios y condiciones confirmados.
- Textos de las fotos accesibles en HTML, fotos reales y portada de 2522 × 2546 píxeles. Carga diferida de imágenes secundarias.
- Bocetos 4 de GitHub con noindex para que la versión de prueba no compita con la web definitiva. Esta medida solo afecta a los tres bocetos 4, no a otros proyectos de GitHub Pages.
- Paquete local `tablao-produccion-seo.zip`, con portada española, `/en/`, `/fr/`, URLs canónicas propias, alternancias de idioma completas, datos para compartir en redes, sitemap y robots.txt.
- Información estructurada de la empresa, Richard, catálogo con los tres plegables y preguntas frecuentes. No hay valoraciones, reseñas, direcciones ni disponibilidad de stock inventadas. La absorción de hasta el 60 % sigue atribuida al fabricante.

El catálogo estructurado ayuda a describir el contenido. No implica que una portada con varios modelos sea elegible para una ficha enriquecida de producto individual. Tampoco se promete un resultado enriquecido por añadir FAQ.

## Búsquedas a trabajar

Son grupos por intención; no son volúmenes de búsqueda medidos.

| Idioma | Intención principal | Consultas útiles |
| --- | --- | --- |
| Español | Comprar una superficie portátil de baile | tablao flamenco portátil, tablao flamenco plegable, tablado para bailar flamenco, tarima flamenca portátil |
| Español | Elegir un modelo | medidas tablao portátil, tablao Lola Peter Karmen, tablao plegable precio |
| Español | Practicar con menos ruido | sordina para tablao, reducir ruido del taconeo, tablao para practicar en casa |
| Inglés | Buscar y comparar el producto | portable flamenco dance floor, folding flamenco dance floor, flamenco practice board |
| Francés | Buscar y comparar el producto | plancher de flamenco portable, plancher de flamenco pliable, plancher pour pratiquer le zapateado |

“Tablao” sin contexto también puede significar local de espectáculos. El contenido debe centrarse en la compra y el uso de los tablaos, no competir por reservas de espectáculos. No se repiten palabras artificialmente ni se crean páginas vacías por cada variante de búsqueda.

## Siguiente paso necesario: publicación y medición

1. Publicar el diseño aprobado en el dominio definitivo. La instalación actual usa WordPress: antes de una sustitución o integración hay que conservar una copia de la web y elegir la forma de publicación. El ZIP preparado no se ha instalado ni debe sobrescribirse a ciegas sobre WordPress.
2. Verificar como visitante sin sesión: HTTP 200, HTTPS, redirección coherente entre www y dominio sin www, páginas ES/EN/FR accesibles, canónicas correctas, sitemap accesible y ausencia de noindex o bloqueos del alojamiento en las páginas finales.
3. Verificar la propiedad del dominio en Google Search Console y Bing Webmaster Tools con la cuenta del titular. No se ha supuesto ni generado un código de verificación. Enviar el sitemap final y solicitar la inspección/indexación de las tres URLs.
4. Revisar que Googlebot, Bingbot y OAI-SearchBot no estén bloqueados por el alojamiento o su firewall. Robots.txt es solo una parte del acceso; no acredita que un buscador ya haya rastreado o indexado la web.
5. Revisar en Search Console los controles vigentes de inclusión en funciones generativas de Google. Medir las consultas, impresiones, clics y consultas por WhatsApp; no usar la posición de una búsqueda aislada como resultado general.

## Contenido con mayor valor para continuar

- Páginas individuales de Lola, Peter y Karmen, con fotos abiertas/cerradas, información propia de cada modelo y preguntas específicas. Servirían también para evaluar marcado de producto individual.
- Demostración auténtica del sonido con y sin sordina, con descripción y transcripción de lo que se explica.
- Vídeo del taller con Richard y explicación del proceso. Presentarlo como experiencia propia del fabricante.
- Casos reales de uso y testimonios con autorización, sin inventar cifras, nombres ni puntuaciones.
- Fotos de los no plegables y condiciones de preparación, entrega y personalización confirmadas por Richard.
- Evidencia o explicación técnica del dato de amortiguación del 60 %, si se quiere dar más protagonismo a esa cifra.
- Enlaces coherentes al dominio desde las redes oficiales; colaboraciones reales con escuelas y profesionales. Sin compras de enlaces ni reseñas.

## Google y búsquedas con IA

El objetivo es que la web sea accesible, describa bien los productos y aporte información verificable que merezca ser citada. Ningún cambio garantiza posiciones, citas de IA ni plazos de indexación.

Google indica que las buenas prácticas SEO siguen siendo la base para sus funciones generativas y no exige un archivo especial llms.txt. OpenAI documenta OAI-SearchBot como rastreador para Search, separado del uso para entrenamiento. No se ha añadido llms.txt como supuesto atajo ni se han insertado instrucciones ocultas dirigidas a una IA.

Fuentes oficiales consultadas:
- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- https://developers.google.com/search/docs/specialty/international/localized-versions
- https://developers.google.com/search/docs/appearance/structured-data/product-snippet
- https://developers.openai.com/api/docs/bots
- https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a

## Reconstruir el paquete

Desde la carpeta del proyecto, ejecutar `python3 scripts/preparar-publicacion-seo.py` después de actualizar los bocetos 4. Genera `produccion-seo/` y `tablao-produccion-seo.zip`, sin publicar nada. Cambiar el dominio en el script si se decide usar otro dominio principal.
