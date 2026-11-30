# Conclusiones
 
## Conclusiones y Recomendaciones
 
### Conclusiones

#### Sobre el Problem Statement y los resultados obtenidos

El Problem Statement ubicó la brecha del tratamiento nutricional en el periodo entre consultas: el nutricionista ya tiene dónde guardar la evaluación, el diagnóstico y el plan, pero no recibe información continua, organizada y confiable sobre lo que el paciente come mientras no lo ve. Las entrevistas de descubrimiento lo confirmaron. Willyan diseña el plan y registra las medidas en Nutrimind; Tatiana reparte la información entre la historia clínica, un Excel por paciente y WhatsApp. Ninguno de los dos registra lo que el paciente come entre consultas: Willyan lo reconstruye con una nueva entrevista y Tatiana dedica cerca de un tercio de la cita a preguntarlo día por día. Del lado del paciente, ambas entrevistadas guardan su plan en WhatsApp y tienen sus medidas repartidas entre fotos del celular, el chat y lo que conserva el nutricionista. Una de ellas lo resumió así: el plan está en WhatsApp, las medidas en un bloc de notas y lo que come cada día, solo en su memoria.

Al cierre del proyecto, Healthify responde a ese problema con cuatro productos en uso. El landing page está publicado en https://landing.healthify.lat, en español e inglés. El backend expone los seis bounded contexts en https://platform.healthify.lat (versión 2.0.2). La app Android (versión 2.2.0) atiende al paciente y al nutricionista, y la app Flutter (versión 1.4.0) le da al nutricionista una herramienta propia para la consulta. Las dos apps se distribuyen firmadas por Firebase App Distribution y como APK en los releases de GitHub. El trabajo se hizo en tres sprints. En el primero el Product Owner aceptó 48 de los 58 elementos comprometidos; en el segundo aceptó las 26 historias del sprint (106 Story Points): las diez que habían quedado pendientes y las 16 del nutricionista implementadas en la app Flutter. El tercero (33 Story Points) atendió dos problemas de la evaluación heurística, la invitación que no se podía compartir y la pestaña Seguimiento recargada, y agregó el recordatorio de cada consulta por correo.

Los principios que el modelo de dominio fijó como respuesta al Problem Statement ya son comportamiento del sistema. El diario del paciente no se borra. La estimación de una foto queda como propuesta hasta que el paciente la confirma o la ajusta. Las comidas y los autopesajes registrados sin conexión se encolan con su identificador y su hora local, y se sincronizan sin duplicarse. La foto viaja sin metadatos EXIF. Las señales automáticas terminan en la bandeja del nutricionista, y la propuesta de ajuste del plan solo cambia algo cuando el profesional la acepta o la edita. El paciente recibe un correo un día y una hora antes de cada consulta, y una consulta cancelada deja de recordarse. WhatsApp sigue siendo el competidor real del periodo entre consultas, porque ambos segmentos ya lo usan como canal de seguimiento.

---

#### Sobre los Assumptions y el comportamiento real de los segmentos

Se asumió que el segmento de pacientes estaría formado por adultos de Lima y Loreto en tratamiento activo para bajar de peso. Las entrevistas confirmaron la edad (pacientes de 19 y 52 años) y la geografía (una paciente en Iquitos y otra en Lima; los nutricionistas atienden en Barranca e Iquitos), pero no confirmaron el motivo: ninguna de las dos pacientes nombró la pérdida de peso como objetivo principal. La paciente de Iquitos llegó tras un examen ocupacional con triglicéridos y glucosa elevados, y la de Lima, para mejorar su alimentación. El segmento se mantiene, definido por el objetivo del tratamiento (sección 1.3), porque el problema que ambas describieron, registrar y comunicar lo que comen entre consultas, es el mismo cualquiera sea el motivo de la consulta. Confirmar ese motivo queda para la muestra ampliada que se recomienda más abajo. La presencia de usuarios en Loreto justificó el diseño offline-first, que la app Android ya implementa con su cola de sincronización.

Se asumió que el paciente buscaría registrar su alimentación con poco tiempo y esfuerzo. Una paciente envía todos los días fotos de sus tres comidas a su nutricionista; la otra abandonó Fitia porque tenía que buscar cada alimento e ingresar las cantidades a mano. Los dos casos llevan a lo mismo: el esfuerzo de registro decide si el paciente sigue o abandona. Por eso la app ofrece el registro por foto como flujo principal y deja el registro manual por catálogo, con alimentos locales, como alternativa.

Se asumió que el paciente querría ver la evolución de su peso. Las pacientes se pesan cada una o dos semanas, y lo hacen en casa, sin supervisión. El equipo separó en el modelo el `Self Weigh In` del paciente de la `Clinical Measurement` del nutricionista y muestra el peso como una `Weight Trend`. En la app, esa tendencia es un promedio móvil de los autopesajes que siguieron el protocolo, y la pantalla explica por qué algunos registros quedan fuera de la línea.

Se asumió que el nutricionista necesita información continua entre consultas y que valoraría una herramienta que no sustituya su criterio. Willyan individualiza cada plan y deriva al endocrinólogo cuando lo considera necesario. Tatiana, ante un paciente que no progresa, revisa primero la adherencia real y luego lo deriva para descartar problemas hormonales, y dijo que una alerta temprana le ahorraría esperar a la siguiente cita. El producto respeta esa forma de trabajar: ningún algoritmo modifica un plan, y cada señal se convierte en un ítem de revisión que espera una decisión humana.

Se asumió que Healthify se diferenciaría por centrarse en el periodo entre consultas. Ninguna de las herramientas observadas cubre de forma estructurada el registro del paciente en ese periodo. El riesgo de duplicidad con Nutrimind creció, sin embargo, porque el producto ya incluye la consulta guiada y la publicación del plan dentro de Healthify. Los supuestos sobre el acceso gratuito y los resultados de negocio (retención, adopción recurrente y crecimiento de usuarios activos) siguen sin validar: requieren usuarios reales durante varias semanas.

Del contraste entre supuestos y comportamiento salieron dos aprendizajes que no estaban previstos. El primero viene de las entrevistas: ambas pacientes valoraron declarar una comida fuera del plan sin justificarse. El equipo modeló el `Off Plan Entry` sin detalle obligatorio, prohibió en el Ubiquitous Language términos como *cheat*, *fail* o *violation* y, en la pregunta «¿Esta comida estaba en tu plan?», la app sugiere una respuesta calculada a partir del plan y del diario, que el paciente puede cambiar. El segundo salió de la implementación: el día del paciente tiene que contarse con su calendario. En el primer sprint el cumplimiento se evaluaba con la fecha UTC, y una comida registrada de noche en Lima caía en el día siguiente; el segundo sprint corrigió el cálculo y reparó los días ya evaluados.

---

#### Sobre los Hypothesis Statements

Cada hipótesis se clasifica en uno de tres niveles de evidencia. Hay **evidencia preliminar favorable** cuando los usuarios declararon la intención o completaron la tarea en una sesión con la app. Una hipótesis queda **comprobada** cuando se observa su uso durante el piloto y cumple el umbral definido en la sección 1.2.2.3, y **refutada** cuando ese uso queda por debajo del umbral de rechazo. Con lo que hay al cierre del proyecto, una sesión de validación por segmento con las apps reales y ningún periodo completo entre consultas, las seis hipótesis quedan en evidencia preliminar favorable.

La Hypothesis Statement 1 planteó que el paciente usaría Healthify de forma recurrente si pudiera registrar su alimentación por foto o a mano de manera sencilla. Ambas pacientes dijeron que usarían a diario un registro por foto con confirmación, siempre que no falle y no las obligue a escribir datos. La app ya implementa ese flujo: el servidor analiza la foto con Gemini, devuelve una estimación con su nivel de confianza y, calculada con las reglas del plan y sin IA, una sugerencia sobre si la comida encaja en él, y el paciente confirma o ajusta. Tras las sesiones de validación se explicó en el diario qué significa una confirmación pendiente y se rotuló el botón de registro. Con la IA activada en el servidor de producción (`Ai__Enabled=true`), el flujo principal ya está disponible para los pacientes. La evaluación de la sección 4.3.4 suma un dato medido: en 14 fotos, la app identificó bien o en parte 12 platos y su error mediano fue de 20 g (20,5 %), aunque solo 8 fotos quedaron dentro del umbral de 25 %. Eso mide la precisión de la estimación, no el uso. La hipótesis queda en evidencia preliminar favorable: es la más riesgosa del Lean UX Canvas, y lo que una paciente dice que hará no garantiza lo que hará durante semanas de registro.

La Hypothesis Statement 2 sostuvo que el paciente seguiría usando la app si pudiera registrar su peso y ver su evolución. La tendencia de peso está implementada, y tras las sesiones de validación se aclaró la pestaña de peso. La frecuencia de pesaje semanal o quincenal sigue indicando que el peso no basta para sostener el uso diario. La hipótesis queda en evidencia preliminar favorable, y su efecto debe medirse junto con el registro de comidas.

La Hypothesis Statement 3 afirmó que los nutricionistas incorporarían Healthify a su seguimiento si tuvieran información continua y organizada sobre la alimentación y el peso de sus pacientes. Tatiana dijo que lo que más le gustaría cambiar es tener toda la información del paciente en un solo lugar. El producto le ofrece al nutricionista el expediente unificado, el monitoreo de cada paciente y una cartera agrupada por acción pendiente, en Android y en Flutter. Desde el tercer sprint, la pestaña Seguimiento muestra primero la semana, la tendencia de peso, los días con registro y la última medición, porque la nutricionista de la sesión de validación dijo que en un celular pequeño tendría que desplazarse demasiado. La hipótesis queda en evidencia preliminar favorable, con lo dicho por dos profesionales; falta medir si el nutricionista abre el expediente antes de cada consulta, y para eso el backend todavía debe registrar ese acceso.

La Hypothesis Statement 4 propuso que los nutricionistas usarían indicadores derivados de la alimentación y del peso para ajustar el tratamiento, sin ajustes automáticos. Tatiana valoró mucho una alerta de inconsistencia, sobre todo para los pacientes que ve cada uno o tres meses. La bandeja de revisión, con la evidencia de cada señal, la señal de consistencia y la propuesta de ajuste que el nutricionista acepta o edita, ya está construida. La hipótesis queda en evidencia preliminar favorable: falta ver si los nutricionistas resuelven los ítems de la bandeja y si esas resoluciones cambian sus decisiones.

La Hypothesis Statement 5 planteó que los nutricionistas relacionarían mejor lo ocurrido entre consultas con el plan si pudieran registrarlo y ajustarlo dentro de Healthify. Es la hipótesis con más riesgo de alcance, porque obligó a construir el acto clínico completo dentro de Healthify. La más riesgosa para la propuesta de valor sigue siendo la H1, como indica el Lean UX Canvas. Las conclusiones anteriores recomendaban empezar `Nutritional Care` con una versión mínima, limitada a publicar las metas vigentes. El equipo construyó la versión completa: la consulta guiada en cuatro pasos (evaluación, diagnóstico, propuesta de metas calculadas y publicación del plan) y el ajuste del plan entre consultas. Al paciente solo le llegan las metas vigentes (`Active Targets`), que confirma al recibirlas. Con esto Healthify sirve al caso de Tatiana, que registra sus ajustes en WhatsApp y a veces pierde el hilo de lo último que indicó. Para Willyan, que ya registra el plan en Nutrimind, la consulta guiada puede sentirse como trabajo duplicado, y eso todavía no se ha probado. La hipótesis queda en evidencia preliminar favorable.

La Hypothesis Statement 6 sostuvo que la adopción dependería de un vínculo digital entre paciente y nutricionista con funciones diferenciadas. Ambas pacientes mantienen una relación uno a uno con su nutricionista y quieren centralizar la información del tratamiento. El producto cubre el ciclo del vínculo: invitación por código QR, consentimiento, revocación, cambio de nutricionista y alta al terminar el tratamiento. Desde el tercer sprint, la nutricionista también puede copiar o compartir el código de la invitación y el paciente puede escribirlo a mano, de modo que la vinculación ya no exige estar juntos en la consulta. La hipótesis queda en evidencia preliminar favorable, porque ninguno de los dos caminos de invitación se ha usado con un paciente real.

<p class="caption"><strong>Tabla 314</strong><br><em>Nivel de evidencia de cada Hypothesis Statement al cierre del proyecto</em></p>

| Hipótesis | Evidencia disponible | Nivel | Qué falta medir |
| --- | --- | --- | --- |
| H1. Registro de comidas por foto o a mano | Intención de uso diario de las dos pacientes; tarea completada en la validación; evaluación de 14 fotos (sección 4.3.4) | Preliminar favorable | Días con registro por paciente y tiempo por registro durante el piloto |
| H2. Registro y tendencia del peso | Tarea completada en la validación; las pacientes se pesan cada una o dos semanas | Preliminar favorable | Autopesajes por paciente y si se sostiene el registro de comidas en la segunda semana |
| H3. Información organizada para el nutricionista | Opinión de dos nutricionistas; tarea completada en la validación | Preliminar favorable | Apertura del expediente antes de cada consulta (falta registrarla) |
| H4. Indicadores sin ajustes automáticos | Señal resuelta en la validación; valoración de la nutricionista | Preliminar favorable | Ítems de la bandeja resueltos en 7 días o menos |
| H5. Plan y ajustes dentro de la app | Consulta en cuatro pasos completada en la validación | Preliminar favorable | Planes publicados o ajustados por paciente activo |
| H6. Vínculo digital entre paciente y nutricionista | Invitación generada en la validación | Preliminar favorable | Invitaciones canjeadas en 24 horas o menos |

---

#### Sobre los criterios de éxito del Lean UX

El Problem Statement fija tres criterios de éxito para un piloto de 14 días: que al menos el 60 % de los pacientes registre una comida o más en el 70 % de los días, que el nutricionista abra el expediente antes del 80 % de sus consultas y que resuelva al menos el 70 % de los ítems de su bandeja en 7 días o menos. Cada Hypothesis Statement tiene además su umbral de aceptación y de rechazo. El Lean UX Canvas usa esos mismos criterios como metas de sus resultados comerciales y agrega una de crecimiento: al cierre del piloto, al menos 5 nutricionistas y 25 pacientes activos, con 1 o más registros en los últimos 7 días.

Al cierre del proyecto ninguno de estos criterios se pudo comprobar, porque ningún paciente ha completado con las apps un periodo entre consultas. Lo que el proyecto deja es un producto que puede medirlos. El modelo del Design Level EventStorming tiene veinticuatro agregados (el código de la versión 2.0.2 tiene veintiséis), ochenta y nueve comandos y noventa y seis eventos de dominio. De esos eventos, ochenta y dos los publica el backend y catorce son eventos implícitos con los que el tablero cierra los comandos que no publican un evento (sección 2.5.1). La frecuencia de registro se puede medir con `Meal Logged` y `Daily Compliance Computed`, y el uso de la información para decidir, con `Review Item Resolved` y `Nutrition Plan Adjusted`. La consulta del expediente antes de la cita todavía no se puede medir, porque el backend no registra cuándo se abre; ese registro es lo primero que falta construir. Esas mediciones son el punto de partida de las recomendaciones.

---

### Recomendaciones

Se recomienda empezar por un piloto de 14 días con nutricionistas y pacientes reales usando las apps que ya se distribuyen por Firebase, y comparar sus resultados con los umbrales del capítulo 1. Con el reconocimiento por foto activo, el piloto puede probar directamente la Hypothesis Statement 1. En 14 días se pueden medir el registro, la apertura del expediente y las desviaciones sostenidas, que necesitan una ventana de al menos siete días. La señal de consistencia, en cambio, no alcanza a llegar al nutricionista: solo escala después de tres semanas en alerta y siete días después de que el paciente vio el aviso. Para probar ese escalamiento, el piloto tendría que durar más de tres semanas o continuar en una segunda etapa. Conviene seguir el costo por análisis de Gemini durante el piloto y ajustar a ese costo la cuota por función que ya aplica el backend, porque el uso diario de varios pacientes multiplica las llamadas al modelo. Durante el piloto se recomienda medir el tiempo promedio por registro, la proporción de estimaciones confirmadas sin ajuste, la proporción de días con al menos un registro, la proporción de ítems de la bandeja que el nutricionista resuelve y los motivos de abandono. Esos datos reemplazarían la intención declarada en las entrevistas por comportamiento observado. Antes del piloto conviene corregir los dos problemas que mostró la evaluación de la sección 4.3.4: la búsqueda en el catálogo, que convirtió unas frambuesas en un caramelo y una manzana en una bebida, y la confianza mostrada, que no distingue un acierto de un error.

Se recomienda probar la consulta guiada con nutricionistas que ya usan otra herramienta clínica, como Willyan con Nutrimind, antes de seguir ampliando `Nutritional Care`. Si el piloto muestra que registrar el plan en Healthify les resulta trabajo duplicado, la alternativa es importar el plan, o al menos las metas vigentes, desde la herramienta que ya usan. Al mismo tiempo, conviene ampliar la muestra de ambos segmentos con pacientes hombres, con pacientes cuyo objetivo declarado sea bajar de peso y con nutricionistas de práctica exclusivamente privada, porque cuatro entrevistas no alcanzan para generalizar.

Se recomienda cerrar lo que el producto deja pendiente antes de salir a usuarios. Las 34 pruebas de interfaz que la app Android agregó en el tercer sprint necesitan un emulador, por lo que su CI no las corre. El backend ya corre sus 1553 pruebas, incluidas las 36 de integración contra MySQL, en cada pull request. De la evaluación heurística queda abierto el problema #9: la app solo existe para Android y la versión para iOS está planificada para una etapa posterior. Mientras tanto, el landing page publicado (versión 3.0.0) informa que la app es gratuita y con qué versiones de Android funciona. Las soluciones a los otros nueve problemas están implementadas, pero no se han vuelto a probar con usuarios por falta de tiempo; conviene verificarlas en las primeras sesiones del piloto.

En cuanto al modelo de negocio, se recomienda validar el acceso gratuito con nutricionistas, preguntando qué funciones profesionales estarían dispuestos a pagar, sin crear barreras para el paciente. El índice de consistencia debería mostrarse a los nutricionistas solo cuando el piloto confirme que les sirve y existan suficientes días de datos para que la señal sea confiable. Después del piloto, la cobertura puede ampliarse a otras regiones del Perú con conectividad intermitente, donde el diseño offline-first ya está probado en la app.

Healthify trata datos de salud, que la Ley N.º 29733 de Protección de Datos Personales (Congreso de la República del Perú, 2011) considera datos sensibles. El producto ya pide aceptar los términos al crear la cuenta, publica una política de privacidad en el landing page, permite revocar el consentimiento, exportar los datos del paciente y apagar las funciones de IA, y seudonimiza lo que envía al modelo. Antes del piloto se recomienda que un abogado revise los términos y la política, e inscribir el banco de datos personales ante la Autoridad Nacional de Protección de Datos Personales. El recordatorio por correo también envía datos de salud fuera de la app: la fecha de la consulta y la preparación indicada viajan por un proveedor de correo externo. Los términos publicados en el landing page lo mencionan, junto con el envío de la foto a Google Gemini. En cada iteración, el equipo debería mantener las dos decisiones que las entrevistas mostraron como más valiosas: la app no juzga ni penaliza al paciente, y la decisión clínica es siempre del nutricionista.

## Video App Validation

### Descripción General

En esta sección, el equipo documenta la evaluación de la aplicación a través de la prueba de usuarios. Para llevar a cabo este proceso, se utiliza Firebase App Distribution, permitiendo la distribución y prueba de la aplicación en distintos dispositivos antes de su lanzamiento.

Las pruebas se realizaron el 30/10/2026 con una nutricionista y una paciente en tratamiento. La nutricionista usó la app Flutter 1.1.0 en un Xiaomi Redmi Note 15, y la paciente, la app Android nativa 1.8.0 en un Samsung Galaxy A57. Las sesiones cubrieron la invitación con código QR, el registro de comidas por foto, la consulta guiada y la revisión de señales en la bandeja.

---

### Distribución de la Aplicación (Firebase App Distribution)

Para facilitar la instalación y evaluación en dispositivos móviles antes del lanzamiento, se habilitaron los siguientes enlaces de distribución:

<p class="caption"><strong>Tabla 315</strong><br><em>Enlaces de distribución de la aplicación en Firebase App Distribution</em></p>

| Plataforma / Build | Enlace de Distribución |
| --- | --- |
| **Healthify App Android** | [Descargar vía Firebase App Distribution](https://appdistribution.firebase.dev/i/1dec518f210ca662) |
| **Healthify App Flutter** | [Descargar vía Firebase App Distribution](https://appdistribution.firebase.dev/i/ff7af63bc7988299) |

---

### Información del Video

<p class="caption"><strong>Tabla 316</strong><br><em>Información del video de validación de la aplicación</em></p>

| Atributo | Contenido |
| --- | --- |
| **Duración** | 12:10 |
| **Link** | [Link del Video de Validación](https://upcedupe-my.sharepoint.com/:v:/g/personal/u202411669_upc_edu_pe/IQCnNkCaYT30S6gZMsa5J7AmAVF4NkGrnCEyjn200FyN5Hk?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D&e=mqTC43) |

---

### Resumen del Video

El video documenta dos sesiones de prueba de usabilidad con usuarios representativos de los roles clave del ecosistema:

* **Validación con Nutricionista (Tatiana Mozombite):** Se evaluó el flujo profesional desde la Landing Page hasta la gestión clínica. La especialista destacó la practicidad de la vinculación inmediata mediante código QR (con vigencia de 24 horas) y el ahorro significativo de tiempo al llegar a la consulta conociendo el registro de comidas del paciente, reduciendo la dependencia de su memoria. Asimismo, validó positivamente la consulta estructurada en 4 pasos (medición, diagnóstico, metas calculadas y restricciones) y la bandeja de alertas entre consultas, valorando que la IA brinde soporte analítico manteniendo siempre la decisión clínica final en el profesional.
* **Validación con Paciente (Larisa Ramírez):** Se evaluó la interacción del paciente en la aplicación móvil. La usuaria resaltó la rapidez y comodidad del registro fotográfico con reconocimiento automático de porciones e IA, así como la facilidad para ajustar gramajes. Resaltó especialmente el enfoque *"sin culpa"*, al no recibir advertencias punitivas en color rojo tras ingerir alimentos fuera del plan, y la visualización del progreso orientada a la tendencia histórica en vez del peso diario.

---

## Video About the product

### Descripción General

Esta sección presenta el Video About-the-Product de **Healthify**, un producto concebido por NutriSync para cerrar la brecha de comunicación y datos clínicos que existe entre una cita nutricional y la siguiente. El video está dirigido a nutricionistas profesionales que buscan visibilidad objetiva de la adherencia de sus pacientes y a personas en tratamiento que necesitan registrar su día a día de forma ágil y sin sentimientos de culpa.

El tono de la comunicación es directo, empático y centrado en la evidencia clínica. El video presenta el landing page y las dos aplicaciones para Android: la nativa, para el paciente y el nutricionista, y la de Flutter, para el nutricionista.

---

### Información del Video

<p class="caption"><strong>Tabla 317</strong><br><em>Información del video About the Product</em></p>

| Atributo | Contenido |
| --- | --- |
| **Duración** | 1:52 |
| **Link** | [Link de about the product](https://upcedupe-my.sharepoint.com/:v:/g/personal/u202417857_upc_edu_pe/IQDHbsYeCvSMRI13NliYkRkLAfnA016SqeyYvBMisFAYgEM?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=yd8QDV) |
| **Captura del Video** | ![Video](../assets/img/conclusions/abouttheproduct.png) |

---

### Resumen del Video

El video introduce el problema cotidiano de los tratamientos nutricionales: entre cita y cita transcurren semanas, y los datos de consumo se dispersan en recuerdos vagos, mensajes de chat u hojas sueltas, provocando que hasta un tercio de cada consulta se gaste simplemente reconstruyendo lo ingerido. Frente a esto, se presenta el valor diferencial de Healthify bajo el lema: *"Lo que pasa entre consultas, ahora sí se ve"*.

A lo largo del video se exhiben las funcionalidades principales del ecosistema:

* **Vinculación inmediata por código QR:** El paciente enlaza su cuenta escaneando el código provisto por el especialista en consulta, otorgando de inmediato su consentimiento informado para compartir registros.
* **Registro de comidas con foto e IA:** El usuario fotografía su plato; el sistema estima automáticamente los alimentos y el gramaje de las porciones mostrando su índice de certeza, permitiendo confirmación o ajuste rápido.
* **Registro "Sin culpa" fuera de plan:** Si el paciente consume un alimento no contemplado en su dieta, puede marcarlo con un solo toque sin recibir advertencias en rojo ni tener que dar explicaciones punitivas.
* **Autopesaje y análisis de tendencia:** La aplicación evalúa la curva de tendencia histórica en lugar de enfocarse en las variaciones puntuales del peso diario.
* **Operatividad offline:** La plataforma almacena registros de manera local y encola la sincronización para operar sin necesidad de conexión a internet.
* **Asistencia con IA ("La IA sugiere, tú decides"):** Provisión de resúmenes semanales de evolución y sugerencias de platos balanceados.
* **Consulta clínica guiada en 4 pasos:** El nutricionista dispone de una herramienta que optimiza la atención en medición antropométrica, diagnóstico sugerido por IA (una función encendida en producción que solo procesa los datos de los pacientes que dieron su consentimiento para la IA), cálculo automático de metas calóricas/macros y publicación del plan.
* **Bandeja de revisión entre consultas:** Permite al nutricionista recibir señales de desviaciones calóricas y adherencia del paciente entre visitas, bajo la regla estricta de que *"la IA propone y el nutricionista decide"*, impidiendo que un algoritmo altere el plan clínico de forma autónoma.

El video culmina indicando que, en esta etapa, el servicio es completamente gratuito para pacientes y nutricionistas a través de `landing.healthify.lat` y la aplicación para Android.

---

### Testimonios de Usuarios

El video incorpora los testimonios de las dos usuarias que participaron en las sesiones de validación de la aplicación:

> "Llego a la consulta sabiendo de lo que comió el paciente cada día, ya no dependo de lo que recuerde."
> **Tatiana Mozombite, Nutricionista – Iquitos**

> "Lo que más me gustó fue la rapidez, que con una foto ya registró todo y que no me hace sentir mal cuando como algo fuera de mi plan de nutrición."
> **Larisa Ramírez, Paciente en tratamiento – Lima**

---

## Video About the team

### Descripción General

Esta sección presenta el Video About-the-Team de Healthify, desarrollado por la startup NutriSync. En este material, el equipo expone los aspectos clave del proceso de investigación, diseño y desarrollo de software: desde la identificación de la brecha de comunicación entre consultas nutricionales y la división de liderazgos técnicos por Bounded Contexts, hasta el crecimiento profesional y las lecciones aprendidas durante los sprints de trabajo colaborativo.

---

### Información del Video

<p class="caption"><strong>Tabla 318</strong><br><em>Información del video About the Team</em></p>

| Atributo | Contenido |
| --- | --- |
| **Duración** | 9:47 |
| **Microsoft Stream** | [Link de about the team](https://upcedupe-my.sharepoint.com/:v:/g/personal/u202417857_upc_edu_pe/IQBt-TjwWeUXRp1ADIwTa_j9Aad_-tXMXTpCCruSw-TbP6M?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=3F8Ehb) |
| **Captura del Video** | ![Video](../assets/img/conclusions/abouttheteam.png) |

---

### Pauta de Secuencias de Contenido

<p class="caption"><strong>Tabla 319</strong><br><em>Pauta de secuencias de contenido del video About the Team</em></p>

| Sección | Inicio (hh:mm:ss) |
| --- | --- |
| Introducción y problema de la consulta nutricional | 00:00:00 |
| Needfinding e investigación de usuarios | 00:00:53 |
| Diseño UX, hipótesis Lean y backlog ágil | 00:01:49 |
| Sprint 1 y desarrollo tecnológico integral | 00:02:35 |
| Evolución tras TB1 y aprendizajes de equipo | 00:03:22 |
| Testimonio – Olenka Priscilla Del Aguila Del Aguila | 00:04:34 |
| Testimonio – Angela Milagros Espinoza Cruz | 00:05:37 |
| Testimonio – Joel Fernando Mora Rivera | 00:06:40 |
| Testimonio – Rose Almendra Vergaray Calderon | 00:07:41 |
| Testimonio – Angel Martin Villarreal Bazan | 00:08:44 |

---

### Resumen del Video

El video comienza abordando la problemática central que da origen a Healthify: el vacío de información que ocurre entre una cita nutricional y la siguiente, donde el nutricionista desconoce lo que su paciente realmente consumió durante semanas. Ante este reto, el equipo de NutriSync adoptó un modelo de liderazgo distribuido donde cada integrante asumió la responsabilidad directa sobre un Bounded Context del backend, un módulo de la app móvil y una sección de la landing page, trabajando bajo GitFlow con ramas por funcionalidad y la revisión de cada Pull Request, en la que participaron todos los integrantes.

En la fase inicial de Needfinding, el equipo entrevistó a dos nutricionistas (Willyan y Tatiana) y a dos pacientes (Evelyn en Iquitos y Larisa en Lima). Descubrieron que los especialistas invertían hasta un tercio de cada cita intentando reconstruir las comidas del paciente, mientras que los usuarios abandonaban soluciones convencionales por lo tedioso que resultaba el registro manual. Estos hallazgos se plasmaron en User Personas, Journey Maps, Empathy Maps y un Event Storming en Miro, consolidando un Lenguaje Ubicuo con términos como "vínculo de cuidado", "autopesaje" e "índice de consistencia", delimitando seis Bounded Contexts con foco nuclear en *Intake & Body Response* y *Monitoring & Adherence*.

La etapa de diseño integró hipótesis formuladas bajo Lean UX, User Stories redactadas con criterios de aceptación en Gherkin, Impact Maps y la priorización del Product Backlog. El prototipado en Figma y el sistema de diseño se rigieron bajo el principio transversal de "registrar sin culpa": la app no penaliza con colores rojos ni exige explicaciones cuando una comida queda fuera del plan.

Durante el Sprint 1, el equipo abordó 245 Story Points distribuidos de forma simultánea en la landing page bilingüe, la app móvil nativa en Android (Kotlin con Jetpack Compose y almacenamiento local) y el backend en .NET 10 bajo Domain-Driven Design (DDD) y CQRS con seis Bounded Contexts desacoplados mediante fachadas ACL y eventos, documentados en Swagger y contenerizados con Docker. Se superaron bloqueos técnicos significativos, como la transición de ML Kit hacia la API de Gemini para la estimación de porciones mediante fotos, la migración a MySQL 8 y ajustes de último momento en el despliegue con GitHub Actions. En los sprints posteriores a la TB1, se implementaron la exportación de expedientes, recuperación de contraseñas por correo, el calendario clínico, el descarte de consultas y recomendaciones alimentarias impulsadas por IA sobre el catálogo propio.

---

### Presentación de Integrantes

**Olenka Priscilla Del Aguila Del Aguila (U202411669):**

* Condujo tres de las cuatro entrevistas a profundidad con nutricionistas y pacientes durante el Needfinding.
* Documentó el Capítulo 4 del informe técnico: la configuración de entornos, el control de versiones, las guías de estilo y las evidencias del Sprint 1 y del Sprint 2.
* En el landing page, implementó el hero y la sección del problema, con un carrusel accesible en español e inglés.
* En el backend, lideró los bounded contexts *Identity & Access Management (IAM)* y *Care Relationship*: autenticación JWT, rotación de refresh tokens, bloqueo temporal de cuentas y consentimiento entre paciente y nutricionista.
* En la app Android, desarrolló la sesión cifrada, la vinculación mediante código QR y el flujo de consentimiento.
* En el backend, modeló el restablecimiento de contraseña con códigos de un solo uso, el cálculo de la ingesta del día y las reglas de la sugerencia de plan.
* En la app Android, implementó el consumo de esa sugerencia, la aceptación de los términos al registrarse y la cartera agrupada por acción pendiente.
* En la app Flutter, construyó la sesión con renovación de token, el registro, la recuperación de contraseña, el cambio de idioma y las pantallas del catálogo de alimentos.

**Angela Milagros Espinoza Cruz (U202415495):**

* Lideró la fase de Needfinding elaborando User Personas, User Task Matrix, Empathy Maps, Journey Maps y el análisis competitivo.
* Lideró el Capítulo 3 del informe: la guía de estilo, la arquitectura de información, los wireframes, los mock-ups, los wireflows, los user flows y el prototipo en Figma.
* En el landing page, programó las páginas «Nosotros» y «Contacto».
* En el backend, lideró el bounded context *Monitoring & Adherence*: ventanas de evaluación, desviaciones, índice de consistencia, trabajos en segundo plano y read models para el expediente del paciente.
* En la app Android, implementó la navegación de paciente y de nutricionista, la persistencia local con Room y el flujo completo de la consulta guiada.
* En el backend, hizo que los días clínicos se evalúen según el calendario del paciente y no según la hora del servidor, y retiró los ocho endpoints que el Sprint 1 dejó marcados como obsoletos.
* En el landing page, rediseñó «Nosotros» y «Contacto» sobre el diseño V10.
* En la app Android, implementó la descarga de los datos del paciente y los recordatorios de consulta con WorkManager y el permiso de notificaciones.
* En la app Flutter, construyó la bandeja de revisión, la propuesta de ajuste, la agenda y los recordatorios locales, y preparó el primer release firmado.

**Joel Fernando Mora Rivera (U20241B227):**

* Diseñó la arquitectura de software con el modelo C4 (diagramas de contexto, contenedores, componentes y despliegue) y el generador de Bounded Context Canvas.
* En el landing page, programó las secciones de funciones para el paciente y para el nutricionista.
* En el backend, lideró los bounded contexts *Food Catalog* e *Intake & Body Response*: la integración con USDA y Open Food Facts, la sincronización sin duplicados de lo registrado sin conexión y el cálculo de la tendencia de peso.
* En la app Android, implementó el catálogo de alimentos con caché local, el progreso del día, la agenda y las consultas del paciente, y las ideas de comidas con IA.
* En el backend, implementó el envío de correo por SMTP y el almacenamiento con hash de los códigos y tokens de recuperación de contraseña, y adjuntó la sugerencia de plan al análisis de fotos usando los nombres del catálogo.
* En el landing page, rediseñó el inicio según Figma V10.
* En la app Android, llevó el detalle de versiones al expediente, armó la semana registrada y aplicó los ajustes de las entrevistas de validación.
* En la app Flutter, implementó la cartera de pacientes, la invitación por QR, el alta, el shell de navegación y el repositorio del catálogo.

**Rose Almendra Vergaray Calderon (U20241D159):**

* Lideró el Capítulo 1 del informe: la descripción de la startup, el análisis 5W2H, el Lean UX y los segmentos objetivo.
* Redactó las User Stories con criterios de aceptación en Gherkin, los Impact Maps y el Product Backlog.
* En el landing page, desarrolló «Cómo funciona», las preguntas frecuentes con filtros y la página de términos y condiciones.
* En el backend, lideró el bounded context *Nutritional Care*: la consulta guiada, el diagnóstico, el cálculo de metas, las versiones del plan y la bandeja de revisión con la propuesta de ajuste por IA.
* En la app Android, desarrolló el diario, el registro de comidas por foto y a mano, el autopesaje y la cola de sincronización sin conexión.
* En el backend, implementó la exportación de datos en ZIP generada en streaming y la verificación del código de restablecimiento, con bloqueo tras cinco intentos fallidos.
* En el landing page, agregó los textos V10 y rediseñó la página de términos.
* En la app Android, construyó el medidor de energía del inicio, la pantalla de recuperación, el menú lateral del paciente y los flujos de CI y de distribución firmada.
* En la app Flutter, implementó el expediente del paciente, el seguimiento y los pasos de la consulta guiada.

**Angel Martin Villarreal Bazan (U202417857):**

* Estructuró el repositorio del informe, coordinó los entregables entre los integrantes y planificó el Sprint 1.
* En el landing page, armó la estructura base, el sistema de diseño y el motor de traducción entre español e inglés.
* En el backend, desarrolló la base en .NET 10 (núcleo compartido, middleware de excepciones y rate limiting), el módulo de IA con Gemini (control de consentimiento y validación de respuestas) y la integración y el despliegue continuos con Docker y GitHub Actions.
* En la app Android, construyó la capa de red, la inyección de dependencias, la cola de sincronización y el sistema de diseño Healthify M3, e integró el código en las ramas `develop` y `main`.
* En la app Flutter, creó la base de la app del nutricionista: núcleo compartido, cliente HTTP con Problem Details, sistema de diseño, localización y CI.
* Configuró la firma de APKs y Firebase App Distribution para distribuir las dos apps.
* En el backend, acotó el razonamiento de Gemini.
* En el landing page, reconstruyó los estilos sobre los tokens V10 y agregó los testimonios.
* En las dos apps, implementó el cierre de derivaciones, y corrigió la prueba que fallaba en el CI de Flutter para publicar la versión 1.3.1.
