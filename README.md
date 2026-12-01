<p align="center"><img src="assets/img/logoUPC.png" alt="Logo UPC" width="65"></p>

<p align="center"><strong>Universidad Peruana de Ciencias Aplicadas</strong></p>
<p align="center"><strong>Carrera de Ingeniería de Software</strong></p>

<br>

<p align="center"><strong>1ACC0238</strong></p>
<p align="center"><strong>Aplicaciones para Dispositivos Móviles</strong></p>
<p align="center">NRC</p>
<p align="center"><strong>13981</strong></p>

<h2 align="center">Informe del Trabajo Final</h2>

<p align="center">Docente</p>
<p align="center"><strong>Mayta Guillermo, Jorge Luis</strong></p>

<br>

<p align="center">Equipo</p>
<p align="center"><strong>NutriSync</strong></p>
<p align="center">Proyecto</p>
<p align="center"><strong>Healthify</strong></p>

<br>

<p align="center"><strong>Integrantes</strong></p>

<table align="center">
  <tr><th>Código</th><th>Apellidos y nombres</th></tr>
  <tr><td>U202411669</td><td>Del Aguila Del Aguila, Olenka Priscilla</td></tr>
  <tr><td>U202415495</td><td>Espinoza Cruz, Angela Milagros</td></tr>
  <tr><td>U20241B227</td><td>Mora Rivera, Joel Fernando</td></tr>
  <tr><td>U20241D159</td><td>Vergaray Calderon, Rose Almendra</td></tr>
  <tr><td>U202417857</td><td>Villarreal Bazan, Angel Martin</td></tr>
</table>

<br>

<p align="center"><strong>Período 202620</strong></p>
<p align="center"><strong>Diciembre 2026</strong></p>

<div style="page-break-after: always"></div>

## REGISTRO DE VERSIONES DEL INFORME

<p class="caption"><strong>Tabla 1</strong><br><em>Registro de versiones del informe</em></p>

| Versión | Fecha | Autor | Descripción de modificación |
| :---: | :---: | :---: | :---: |
| 0.1.0 | 28/08/2026 | Angel Villarreal | Commit inicial del repositorio (`main`) |
| 0.2.0 | 02/09/2026 | Angel Villarreal | Estructura del README; logo UPC y fotos de integrantes; esquemas de student outcome, objetivos SMART, capítulos I–IV, conclusiones, glosario, bibliografía y anexos (`feature/setup`) |
| 0.3.0 | 02/09/2026 – 03/09/2026 | Joel Mora | Sección 2.5.3 Software Architecture: diagramas de contexto, contenedores, componentes (frontend y backend) y despliegue (`feature/software-architecture`) |
| 0.4.0 | 03/09/2026 – 05/09/2026 | Rose Vergaray | Cap. 1: descripción de la startup, análisis 5W2H, Lean UX (problem statement, assumptions, hypothesis statements, canvas) y segmentos objetivo (`feature/chapter1-introduction`) |
| 0.5.0 | 07/09/2026 | Angel Villarreal / Olenka Del Aguila | Tactical-level DDD de los bounded contexts Intake & Body Response, Monitoring & Adherence, Care Relationship, Nutritional Care, IAM y Food Catalog: capas, diagramas de componentes, clases y base de datos (`feature/chapter2-bounded-context`) |
| 0.6.0 | 08/09/2026 – 09/09/2026 | Angela Espinoza | Needfinding: personas, user journey mapping, empathy mapping, user task matrix; análisis competitivo (landscape, SWOT, logos) y estrategias frente a competidores (`feature/chapter2-needfinding`) |
| 0.7.0 | 08/09/2026 – 09/09/2026 | Joel Mora | Actualización de la tecnología de base de datos a MySQL 8 en secciones 2.5.3–2.5.3.4 y sus diagramas (`feature/software-architecture`) |
| 0.8.0 | 08/09/2026 – 09/09/2026 | Rose Vergaray | User, technical y spike stories; impact mapping de paciente y nutricionista; product backlog (tabla y tablero); corrección de apellido en README (`feature/chapter2-requirements-specification`) |
| 0.9.0 | 09/09/2026 – 11/09/2026 | Todos los integrantes | Strategic-level DDD: Big Picture y Design Level EventStorming, ubiquitous language, candidate context discovery, domain message flows, bounded context canvases y context mapping (`feature/chapter2-bounded-context`) |
| 0.10.0 | 12/09/2026 | Todos los integrantes | Integración de ramas a `develop` (PR #3–#7); entradas de los bounded contexts en la tabla de contenidos del README |
| 0.11.0 | 13/09/2026 | Todos los integrantes | Acciones y conclusiones ABET 7.c.1 y 7.c.2; objetivos SMART de cada integrante; adición de las entrevistas |
| 1.0.0 | 16/09/2026 | Angel Villarreal | AV1 Report |
| 1.1.0 | 01/10/2026 – 09/10/2026 | Angel Villarreal | Configuración del repositorio (`.gitignore`, exportación a PDF con Markdown PDF y hoja de estilos de impresión); repositorios del proyecto y evidencia de insights en el README; leyendas de tablas en README, glosario y objetivos SMART; enunciado del criterio ABET; fotos del equipo con tamaño fijo y comprimidas; enlaces de prototipo, website, webservice y video TB1 en anexos (`feature/report-setup-tb1`) |
| 1.2.0 | 01/10/2026 – 09/10/2026 | Joel Mora | Diagramas de componentes C4 y de base de datos actualizados para los seis bounded contexts; extensiones de los diagramas de clases de Intake & Body Response, Monitoring & Adherence, Nutritional Care, Care Relationship, IAM y Food Catalog; generador y imágenes del Bounded Context Canvas v5 (`feature/diagrams-tb1`) |
| 1.3.0 | 01/10/2026 – 08/10/2026 | Rose Vergaray | Cap. 2: actualización de las user stories (vínculo de cuidado, ingesta, monitoreo, expediente, flujo clínico, identidad y offline, landing page, IA), technical y spike stories, product backlog, correcciones en competidores, entrevistas y needfinding, y secciones de DDD estratégico, arquitectura y DDD táctico (`feature/chapter2-report`) |
| 1.4.0 | 01/10/2026 – 09/10/2026 | Angela Espinoza | Cap. 3: guía de estilo, sistemas de organización, etiquetado, búsqueda y navegación, SEO y metaetiquetas, wireframes y mock-ups del landing page, y wireframes, wireflows, mock-ups, user flows y prototipo de la aplicación móvil (`feature/chapter3-uiux`) |
| 1.5.0 | 02/10/2026 – 09/10/2026 | Olenka Del Aguila | Cap. 4: configuración del entorno de desarrollo, control de código fuente, guía de estilo y despliegue; Sprint 1 con planning, líderes y colaboradores, backlog, evidencias de desarrollo, pruebas, ejecución, documentación de servicios y despliegue, y capturas de la aplicación y la API (`feature/chapter4-sprint1`) |
| 2.0.0 | 09/10/2026 | Angel Villarreal | TB1 Report |
| 2.1.0 | 10/10/2026 | Angel Villarreal | Video de la exposición TB1 en anexos; cambio de ML Kit a Gemini en el capítulo 2 (`feature/tb1-release`) |
| 2.2.0 | 10/10/2026 – 03/11/2026 | Rose Vergaray | Cap. 2: actualización de user stories y criterios de aceptación (invitación con vigencia, pesaje en ayunas, ajuste del plan entre consultas, expediente y evaluación) |
| 2.3.0 | 10/10/2026 – 03/11/2026 | Angela Espinoza | Cap. 3: guía de estilo y tipografía del landing page V10, nuevas secciones del home y mock-ups y wireframes del landing en escritorio y móvil |
| 2.4.0 | 10/10/2026 – 03/11/2026 | Joel Mora | Diagrama de despliegue actualizado con la app Flutter y Firebase App Distribution |
| 2.5.0 | 10/10/2026 – 03/11/2026 | Olenka Del Aguila | Cap. 4: ajuste del Sprint 1 (48 de 58 elementos aceptados, 206 de 245 Story Points) y Sprint 2 con planning, backlog, evidencias de desarrollo, pruebas, ejecución, documentación de servicios, despliegue y colaboración (`feature/sprint-2`) |
| 2.6.0 | 03/11/2026 | Angel Villarreal | Repositorio de la app Flutter en el README; enlaces de Firebase App Distribution de las apps Android y Flutter en anexos (`feature/sprint-2`) |
| 3.0.0 | 09/11/2026 | Angel Villarreal | AV2 Report |
| 3.1.0 | 10/11/2026 – 23/11/2026 | Angela Espinoza / Angel Villarreal | Cap. 4: capturas de las soluciones a los problemas #8 y #10 de la evaluación heurística; espacio para el video de exposición del TB2 en anexos y para la captura de Insights del TB2 |
| 3.2.0 | 23/11/2026 – 28/11/2026 | Joel Mora / Olenka Del Aguila / Rose Vergaray / Angel Villarreal | Cap. 4: Sprint 3 con planning, líderes y colaboradores, backlog, evidencias de desarrollo, pruebas, ejecución, documentación de servicios, despliegue y colaboración; sección 4.1 actualizada (versiones vigentes, pruebas de interfaz de Android, variables de los recordatorios, ejemplos de ramas y alcances de commits) y renumeración de tablas y figuras |
| 3.3.0 | 23/11/2026 – 28/11/2026 | Rose Vergaray | Cap. 2: escenarios nuevos en US01, US04, US16, US20, US39 y TS10; columna Sprint del Product Backlog con el sprint en que se aceptó cada historia |
| 3.4.0 | 23/11/2026 – 28/11/2026 | Angela Espinoza / Olenka Del Aguila / Angel Villarreal | Conclusiones y recomendaciones finales; acciones y conclusiones TB2 del student outcome; índice con el Sprint 3 |
| 3.5.0 | 26/11/2026 | Angel Villarreal | Cap. 2: diagramas C4 de la sección 2.5.3 rehechos en un único workspace de Structurizr DSL (`docs/c4-diagrams/structurizr/workspace.dsl`): contexto sin ML Kit, push ni proveedor de identidad y con Gemini y SMTP; contenedores con la aplicación Android, su base de datos local y la aplicación Flutter; componentes separados por aplicación (Android y Flutter) y backend con los módulos Shared y ReadModels; despliegue como entorno `Production`; renumeración de figuras |
| 3.6.0 | 27/11/2026 | Angela Espinoza / Olenka Del Aguila / Angel Villarreal / Rose Vergaray / Joel Mora | Correcciones del feedback del TB2: diagramas C4, de clases y de base de datos regenerados y legibles; criterios medibles, segmentos y citas APA en los capítulos 1 y 2; validación, evaluación heurística, evaluación del reconocimiento por foto y pruebas del backend actualizadas en el capítulo 4; conclusiones con escala de evidencia; informe completo en un solo archivo con `tools/build_md.py` y `tools/build_pdf.py` |
| 4.0.2 | 01/12/2026 | Angel Villarreal | TB2 Report |

<div style="page-break-after: always"></div>

## PROJECT REPORT COLLABORATION INSIGHTS

Repositorio del informe del proyecto en GitHub: [healthify-report](https://github.com/upc-pre-202620-1acc0238-13981-nutrisync/healthify-report) <br>
Repositorio de la website: [healthify-website](https://github.com/upc-pre-202620-1acc0238-13981-nutrisync/healthify-website) <br>
Repositorio de los web services: [healthify-platform](https://github.com/upc-pre-202620-1acc0238-13981-nutrisync/healthify-platform)<br>
Repositorio de la app en Android Studio: [healthify-android-app](https://github.com/upc-pre-202620-1acc0238-13981-nutrisync/healthify-android-app)<br>
Repositorio de la app en Flutter: [healthify-flutter-app](https://github.com/upc-pre-202620-1acc0238-13981-nutrisync/healthify-flutter-app)<br>

AV1:<br>

<p class="caption"><strong>Figura 1</strong><br><em>Captura de GitHub Insights del repositorio del informe al cierre del AV1</em></p>

![Report](./assets/img/insights/av1.png)

TB1:<br>

<p class="caption"><strong>Figura 2</strong><br><em>Captura de GitHub Insights del repositorio del informe al cierre del TB1</em></p>

![Report](./assets/img/insights/tb1.png)

AV2:<br>

<p class="caption"><strong>Figura 3</strong><br><em>Captura de GitHub Insights del repositorio del informe al cierre del AV2</em></p>

![Report](./assets/img/insights/av2.png)

TB2:<br>

<p class="caption"><strong>Figura 4</strong><br><em>Captura de GitHub Insights del repositorio del informe al cierre del TB2</em></p>

![Report](./assets/img/insights/tb2.png)

<div style="page-break-after: always"></div>

## CONTENIDO

[STUDENT OUTCOME](report/01-student-outcome.md)

[OBJETIVOS SMART](report/02-smart-objetives.md)

[CAPÍTULO I: INTRODUCCIÓN](report/11-chapter1-introduction.md)

- [1.1. Startup Profile](report/11-chapter1-introduction.md#11-startup-profile)
  - [1.1.1. Descripción de la startup](report/11-chapter1-introduction.md#111-descripción-de-la-startup)
  - [1.1.2. Perfiles de integrantes del equipo](report/11-chapter1-introduction.md#112-perfiles-de-integrantes-del-equipo)
- [1.2. Solution Profile](report/11-chapter1-introduction.md#12-solution-profile)
  - [1.2.1. Antecedentes y problemática](report/11-chapter1-introduction.md#121-antecedentes-y-problemática)
  - [1.2.2. Lean UX Process](report/11-chapter1-introduction.md#122-lean-ux-process)
    - [1.2.2.1. Lean UX Problem Statements](report/11-chapter1-introduction.md#1221-lean-ux-problem-statements)
    - [1.2.2.2. Lean UX Assumptions](report/11-chapter1-introduction.md#1222-lean-ux-assumptions)
    - [1.2.2.3. Lean UX Hypothesis Statements](report/11-chapter1-introduction.md#1223-lean-ux-hypothesis-statements)
    - [1.2.2.4. Lean UX Canvas](report/11-chapter1-introduction.md#1224-lean-ux-canvas)
- [1.3. Segmentos Objetivo](report/11-chapter1-introduction.md#13-segmentos-objetivo)

[CAPÍTULO II: REQUIREMENTS DEVELOPMENT AND SOFTWARE SOLUTION DESIGN](report/12-chapter2-requirements-development-and-software-solution-design.md)

- [2.1. Competidores](report/12-chapter2-requirements-development-and-software-solution-design.md#21-competidores)
  - [2.1.1. Análisis competitivo](report/12-chapter2-requirements-development-and-software-solution-design.md#211-análisis-competitivo)
  - [2.1.2. Estrategias y tácticas frente a competidores](report/12-chapter2-requirements-development-and-software-solution-design.md#212-estrategias-y-tácticas-frente-a-competidores)
- [2.2. Entrevistas](report/12-chapter2-requirements-development-and-software-solution-design.md#22-entrevistas)
  - [2.2.1. Diseño de entrevistas](report/12-chapter2-requirements-development-and-software-solution-design.md#221-diseño-de-entrevistas)
  - [2.2.2. Registro de entrevistas](report/12-chapter2-requirements-development-and-software-solution-design.md#222-registro-de-entrevistas)
  - [2.2.3. Análisis de entrevistas](report/12-chapter2-requirements-development-and-software-solution-design.md#223-análisis-de-entrevistas)
- [2.3. Needfinding](report/12-chapter2-requirements-development-and-software-solution-design.md#23-needfinding)
  - [2.3.1. User Personas](report/12-chapter2-requirements-development-and-software-solution-design.md#231-user-personas)
  - [2.3.2. User Task Matrix](report/12-chapter2-requirements-development-and-software-solution-design.md#232-user-task-matrix)
  - [2.3.3. User Journey Mapping](report/12-chapter2-requirements-development-and-software-solution-design.md#233-user-journey-mapping)
  - [2.3.4. Empathy Mapping](report/12-chapter2-requirements-development-and-software-solution-design.md#234-empathy-mapping)
  - [2.3.5. Big Picture EventStorming](report/12-chapter2-requirements-development-and-software-solution-design.md#235-big-picture-eventstorming)
  - [2.3.6. Ubiquitous Language](report/12-chapter2-requirements-development-and-software-solution-design.md#236-ubiquitous-language)
- [2.4. Requirements Specification](report/12-chapter2-requirements-development-and-software-solution-design.md#24-requirements-specification)
  - [2.4.1. User Stories](report/12-chapter2-requirements-development-and-software-solution-design.md#241-user-stories)
  - [2.4.2. Impact Mapping](report/12-chapter2-requirements-development-and-software-solution-design.md#242-impact-mapping)
  - [2.4.3. Product Backlog](report/12-chapter2-requirements-development-and-software-solution-design.md#243-product-backlog)
- [2.5. Strategic-Level Domain-Driven Design](report/12-chapter2-requirements-development-and-software-solution-design.md#25-strategic-level-domain-driven-design)
  - [2.5.1. EventStorming](report/12-chapter2-requirements-development-and-software-solution-design.md#251-eventstorming)
    - [2.5.1.1. Candidate Context Discovery](report/12-chapter2-requirements-development-and-software-solution-design.md#2511-candidate-context-discovery)
    - [2.5.1.2. Domain Message Flows Modeling](report/12-chapter2-requirements-development-and-software-solution-design.md#2512-domain-message-flows-modeling)
    - [2.5.1.3. Bounded Context Canvases](report/12-chapter2-requirements-development-and-software-solution-design.md#2513-bounded-context-canvases)
  - [2.5.2. Context Mapping](report/12-chapter2-requirements-development-and-software-solution-design.md#252-context-mapping)
  - [2.5.3. Software Architecture](report/12-chapter2-requirements-development-and-software-solution-design.md#253-software-architecture)
    - [2.5.3.1. Software Architecture Context Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2531-software-architecture-context-level-diagrams)
    - [2.5.3.2. Software Architecture Container Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2532-software-architecture-container-level-diagrams)
    - [2.5.3.3. Software Architecture Components Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2533-software-architecture-components-diagrams)
    - [2.5.3.4. Software Architecture Deployment Diagram](report/12-chapter2-requirements-development-and-software-solution-design.md#2534-software-architecture-deployment-diagram)
- [2.6. Tactical-Level Domain-Driven Design](report/12-chapter2-requirements-development-and-software-solution-design.md#26-tactical-level-domain-driven-design)
  - [2.6.1. Bounded Context: Intake &amp; Body Response](report/12-chapter2-requirements-development-and-software-solution-design.md#261-bounded-context-intake--body-response)
    - [2.6.1.1. Domain Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2611-domain-layer)
    - [2.6.1.2. Interface Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2612-interface-layer)
    - [2.6.1.3. Application Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2613-application-layer)
    - [2.6.1.4. Infrastructure Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2614-infrastructure-layer)
    - [2.6.1.5. Bounded Context Software Architecture Component Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2615-bounded-context-software-architecture-component-level-diagrams)
    - [2.6.1.6. Bounded Context Software Architecture Code Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2616-bounded-context-software-architecture-code-level-diagrams)
      - [2.6.1.6.1. Bounded Context Domain Layer Class Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#26161-bounded-context-domain-layer-class-diagrams)
      - [2.6.1.6.2. Bounded Context Database Design Diagram](report/12-chapter2-requirements-development-and-software-solution-design.md#26162-bounded-context-database-design-diagram)
  - [2.6.2. Bounded Context: Monitoring &amp; Adherence](report/12-chapter2-requirements-development-and-software-solution-design.md#262-bounded-context-monitoring--adherence)
    - [2.6.2.1. Domain Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2621-domain-layer)
    - [2.6.2.2. Interface Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2622-interface-layer)
    - [2.6.2.3. Application Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2623-application-layer)
    - [2.6.2.4. Infrastructure Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2624-infrastructure-layer)
    - [2.6.2.5. Bounded Context Software Architecture Component Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2625-bounded-context-software-architecture-component-level-diagrams)
    - [2.6.2.6. Bounded Context Software Architecture Code Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2626-bounded-context-software-architecture-code-level-diagrams)
      - [2.6.2.6.1. Bounded Context Domain Layer Class Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#26261-bounded-context-domain-layer-class-diagrams)
      - [2.6.2.6.2. Bounded Context Database Design Diagram](report/12-chapter2-requirements-development-and-software-solution-design.md#26262-bounded-context-database-design-diagram)
  - [2.6.3. Bounded Context: Care Relationship](report/12-chapter2-requirements-development-and-software-solution-design.md#263-bounded-context-care-relationship)
    - [2.6.3.1. Domain Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2631-domain-layer)
    - [2.6.3.2. Interface Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2632-interface-layer)
    - [2.6.3.3. Application Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2633-application-layer)
    - [2.6.3.4. Infrastructure Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2634-infrastructure-layer)
    - [2.6.3.5. Bounded Context Software Architecture Component Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2635-bounded-context-software-architecture-component-level-diagrams)
    - [2.6.3.6. Bounded Context Software Architecture Code Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2636-bounded-context-software-architecture-code-level-diagrams)
      - [2.6.3.6.1. Bounded Context Domain Layer Class Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#26361-bounded-context-domain-layer-class-diagrams)
      - [2.6.3.6.2. Bounded Context Database Design Diagram](report/12-chapter2-requirements-development-and-software-solution-design.md#26362-bounded-context-database-design-diagram)
  - [2.6.4. Bounded Context: Nutritional Care](report/12-chapter2-requirements-development-and-software-solution-design.md#264-bounded-context-nutritional-care)
    - [2.6.4.1. Domain Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2641-domain-layer)
    - [2.6.4.2. Interface Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2642-interface-layer)
    - [2.6.4.3. Application Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2643-application-layer)
    - [2.6.4.4. Infrastructure Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2644-infrastructure-layer)
    - [2.6.4.5. Bounded Context Software Architecture Component Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2645-bounded-context-software-architecture-component-level-diagrams)
    - [2.6.4.6. Bounded Context Software Architecture Code Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2646-bounded-context-software-architecture-code-level-diagrams)
      - [2.6.4.6.1. Bounded Context Domain Layer Class Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#26461-bounded-context-domain-layer-class-diagrams)
      - [2.6.4.6.2. Bounded Context Database Design Diagram](report/12-chapter2-requirements-development-and-software-solution-design.md#26462-bounded-context-database-design-diagram)
  - [2.6.5. Bounded Context: IAM](report/12-chapter2-requirements-development-and-software-solution-design.md#265-bounded-context-iam)
    - [2.6.5.1. Domain Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2651-domain-layer)
    - [2.6.5.2. Interface Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2652-interface-layer)
    - [2.6.5.3. Application Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2653-application-layer)
    - [2.6.5.4. Infrastructure Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2654-infrastructure-layer)
    - [2.6.5.5. Bounded Context Software Architecture Component Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2655-bounded-context-software-architecture-component-level-diagrams)
    - [2.6.5.6. Bounded Context Software Architecture Code Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2656-bounded-context-software-architecture-code-level-diagrams)
      - [2.6.5.6.1. Bounded Context Domain Layer Class Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#26561-bounded-context-domain-layer-class-diagrams)
      - [2.6.5.6.2. Bounded Context Database Design Diagram](report/12-chapter2-requirements-development-and-software-solution-design.md#26562-bounded-context-database-design-diagram)
  - [2.6.6. Bounded Context: Food Catalog](report/12-chapter2-requirements-development-and-software-solution-design.md#266-bounded-context-food-catalog)
    - [2.6.6.1. Domain Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2661-domain-layer)
    - [2.6.6.2. Interface Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2662-interface-layer)
    - [2.6.6.3. Application Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2663-application-layer)
    - [2.6.6.4. Infrastructure Layer](report/12-chapter2-requirements-development-and-software-solution-design.md#2664-infrastructure-layer)
    - [2.6.6.5. Bounded Context Software Architecture Component Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2665-bounded-context-software-architecture-component-level-diagrams)
    - [2.6.6.6. Bounded Context Software Architecture Code Level Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#2666-bounded-context-software-architecture-code-level-diagrams)
      - [2.6.6.6.1. Bounded Context Domain Layer Class Diagrams](report/12-chapter2-requirements-development-and-software-solution-design.md#26661-bounded-context-domain-layer-class-diagrams)
      - [2.6.6.6.2. Bounded Context Database Design Diagram](report/12-chapter2-requirements-development-and-software-solution-design.md#26662-bounded-context-database-design-diagram)

[CAPÍTULO III: SOLUTION UI/UX DESIGN](report/13-chapter3-solution-ui-ux-design.md)

- [3.1. Product design](report/13-chapter3-solution-ui-ux-design.md#31-product-design)
  - [3.1.1. Style Guidelines](report/13-chapter3-solution-ui-ux-design.md#311-style-guidelines)
    - [3.1.1.1. General Style Guidelines](report/13-chapter3-solution-ui-ux-design.md#3111-general-style-guidelines)
  - [3.1.2. Information Architecture](report/13-chapter3-solution-ui-ux-design.md#312-information-architecture)
    - [3.1.2.1. Organization Systems](report/13-chapter3-solution-ui-ux-design.md#3121-organization-systems)
    - [3.1.2.2. Labelling Systems](report/13-chapter3-solution-ui-ux-design.md#3122-labelling-systems)
    - [3.1.2.3. SEO Tags and Meta Tags](report/13-chapter3-solution-ui-ux-design.md#3123-seo-tags-and-meta-tags)
    - [3.1.2.4. Searching Systems](report/13-chapter3-solution-ui-ux-design.md#3124-searching-systems)
    - [3.1.2.5. Navigation Systems](report/13-chapter3-solution-ui-ux-design.md#3125-navigation-systems)
  - [3.1.3. Landing Page UI Design](report/13-chapter3-solution-ui-ux-design.md#313-landing-page-ui-design)
    - [3.1.3.1. Landing Page Wireframe](report/13-chapter3-solution-ui-ux-design.md#3131-landing-page-wireframe)
    - [3.1.3.2. Landing Page Mock-up](report/13-chapter3-solution-ui-ux-design.md#3132-landing-page-mock-up)
  - [3.1.4. Mobile Applications UX/UI Design](report/13-chapter3-solution-ui-ux-design.md#314-mobile-applications-uxui-design)
    - [3.1.4.1. Mobile Applications Wireframes](report/13-chapter3-solution-ui-ux-design.md#3141-mobile-applications-wireframes)
    - [3.1.4.2. Mobile Applications Wireflow Diagrams](report/13-chapter3-solution-ui-ux-design.md#3142-mobile-applications-wireflow-diagrams)
    - [3.1.4.3. Mobile Applications Mock-ups](report/13-chapter3-solution-ui-ux-design.md#3143-mobile-applications-mock-ups)
    - [3.1.4.4. Mobile Applications User Flow Diagrams](report/13-chapter3-solution-ui-ux-design.md#3144-mobile-applications-user-flow-diagrams)
    - [3.1.4.5. Mobile Applications Prototyping](report/13-chapter3-solution-ui-ux-design.md#3145-mobile-applications-prototyping)

[CAPÍTULO IV: PRODUCT IMPLEMENTATION & VALIDATION](report/14-chapter4-product-implementation-and-validation.md)

- [4.1. Software Configuration Management](report/14-chapter4-product-implementation-and-validation.md#41-software-configuration-management)
  - [4.1.1. Software Development Environment Configuration](report/14-chapter4-product-implementation-and-validation.md#411-software-development-environment-configuration)
  - [4.1.2. Source Code Management](report/14-chapter4-product-implementation-and-validation.md#412-source-code-management)
  - [4.1.3. Source Code Style Guide & Conventions](report/14-chapter4-product-implementation-and-validation.md#413-source-code-style-guide--conventions)
  - [4.1.4. Software Deployment Configuration](report/14-chapter4-product-implementation-and-validation.md#414-software-deployment-configuration)
- [4.2. Landing Page & Mobile Application Implementation](report/14-chapter4-product-implementation-and-validation.md#42-landing-page--mobile-application-implementation)
  - [4.2.1. Sprint 1](report/14-chapter4-product-implementation-and-validation.md#421-sprint-1)
    - [4.2.1.1. Sprint Planning 1](report/14-chapter4-product-implementation-and-validation.md#4211-sprint-planning-1)
    - [4.2.1.2. Aspect Leaders and Collaborators](report/14-chapter4-product-implementation-and-validation.md#4212-aspect-leaders-and-collaborators)
    - [4.2.1.3. Sprint Backlog 1](report/14-chapter4-product-implementation-and-validation.md#4213-sprint-backlog-1)
    - [4.2.1.4. Development Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4214-development-evidence-for-sprint-review)
    - [4.2.1.5. Testing Suite Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4215-testing-suite-evidence-for-sprint-review)
    - [4.2.1.6. Execution Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4216-execution-evidence-for-sprint-review)
    - [4.2.1.7. Services Documentation Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4217-services-documentation-evidence-for-sprint-review)
    - [4.2.1.8. Software Deployment Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4218-software-deployment-evidence-for-sprint-review)
    - [4.2.1.9. Team Collaboration Insights during Sprint](report/14-chapter4-product-implementation-and-validation.md#4219-team-collaboration-insights-during-sprint)
  - [4.2.2. Sprint 2](report/14-chapter4-product-implementation-and-validation.md#422-sprint-2)
    - [4.2.2.1. Sprint Planning 2](report/14-chapter4-product-implementation-and-validation.md#4221-sprint-planning-2)
    - [4.2.2.2. Aspect Leaders and Collaborators](report/14-chapter4-product-implementation-and-validation.md#4222-aspect-leaders-and-collaborators)
    - [4.2.2.3. Sprint Backlog 2](report/14-chapter4-product-implementation-and-validation.md#4223-sprint-backlog-2)
    - [4.2.2.4. Development Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4224-development-evidence-for-sprint-review)
    - [4.2.2.5. Testing Suite Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4225-testing-suite-evidence-for-sprint-review)
    - [4.2.2.6. Execution Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4226-execution-evidence-for-sprint-review)
    - [4.2.2.7. Services Documentation Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4227-services-documentation-evidence-for-sprint-review)
    - [4.2.2.8. Software Deployment Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4228-software-deployment-evidence-for-sprint-review)
    - [4.2.2.9. Team Collaboration Insights during Sprint](report/14-chapter4-product-implementation-and-validation.md#4229-team-collaboration-insights-during-sprint)
  - [4.2.3. Sprint 3](report/14-chapter4-product-implementation-and-validation.md#423-sprint-3)
    - [4.2.3.1. Sprint Planning 3](report/14-chapter4-product-implementation-and-validation.md#4231-sprint-planning-3)
    - [4.2.3.2. Aspect Leaders and Collaborators](report/14-chapter4-product-implementation-and-validation.md#4232-aspect-leaders-and-collaborators)
    - [4.2.3.3. Sprint Backlog 3](report/14-chapter4-product-implementation-and-validation.md#4233-sprint-backlog-3)
    - [4.2.3.4. Development Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4234-development-evidence-for-sprint-review)
    - [4.2.3.5. Testing Suite Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4235-testing-suite-evidence-for-sprint-review)
    - [4.2.3.6. Execution Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4236-execution-evidence-for-sprint-review)
    - [4.2.3.7. Services Documentation Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4237-services-documentation-evidence-for-sprint-review)
    - [4.2.3.8. Software Deployment Evidence for Sprint Review](report/14-chapter4-product-implementation-and-validation.md#4238-software-deployment-evidence-for-sprint-review)
    - [4.2.3.9. Team Collaboration Insights during Sprint](report/14-chapter4-product-implementation-and-validation.md#4239-team-collaboration-insights-during-sprint)
- [4.3. Validation Interviews](report/14-chapter4-product-implementation-and-validation.md#43-validation-interviews)
  - [4.3.1. Diseño de Entrevistas](report/14-chapter4-product-implementation-and-validation.md#431-diseño-de-entrevistas)
  - [4.3.2. Registro de Entrevistas](report/14-chapter4-product-implementation-and-validation.md#432-registro-de-entrevistas)
  - [4.3.3. Evaluaciones según heurísticas](report/14-chapter4-product-implementation-and-validation.md#433-evaluaciones-según-heurísticas)
  - [4.3.4. Evaluación del reconocimiento de alimentos](report/14-chapter4-product-implementation-and-validation.md#434-evaluación-del-reconocimiento-de-alimentos)

[Conclusiones](report/27-conclusions.md)

[Glosario](report/28-glossary.md)

[Bibliografía](report/29-bibliography.md)

[Anexos](report/30-annexes.md)

<div style="page-break-after: always"></div>
