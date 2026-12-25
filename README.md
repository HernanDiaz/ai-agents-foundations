<!-- Encabezado en HTML: GitHub Pages no interpreta Markdown dentro de un <div>, y así se ve igual en los dos sitios. -->
<div align="center">
  <h1>Agentes I: fundamentos</h1>
  <h3><em>Construir agentes con modelos de lenguaje abiertos en Python, desde el bucle hasta un agente de programación</em></h3>
  <p>por <strong>Hernán Díaz Rodríguez, PhD</strong> · Profesor en la Universidad de Oviedo</p>
  <p>
    <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.es"><img src="https://img.shields.io/badge/Licencia-CC%20BY--NC%204.0-lightgrey.svg" alt="Licencia: CC BY-NC 4.0"></a>
    <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
    <img src="https://img.shields.io/badge/Colab-GPU%20T4%20gratuita-orange?logo=googlecolab" alt="Colab">
  </p>
  <p>
    <a href="https://www.amazon.es/dp/B0HNJPT51T"><img src="https://img.shields.io/badge/Amazon-Tapa%20blanda-FF9900?logo=amazon&logoColor=white" alt="Tapa blanda en Amazon"></a>
    <a href="https://www.amazon.es/dp/B0HNHBBPXW"><img src="https://img.shields.io/badge/Amazon-Kindle-FF9900?logo=amazon&logoColor=white" alt="Kindle en Amazon"></a>
  </p>
</div>

---

## El libro

**Agentes I: fundamentos** enseña a construir agentes: programas en los que un modelo de lenguaje decide el siguiente paso, lo ejecuta con herramientas, mira el resultado y vuelve a decidir hasta terminar la tarea. A lo largo de doce capítulos, el agente de operaciones de **Ciclos Norte**, una tienda de bicicletas de Oviedo, aprende a tramitar devoluciones, cambiar tallas, preparar presupuestos y avisar a los clientes: el bucle del agente, las herramientas, la planificación, la reflexión, la exploración de alternativas, la memoria, las bibliotecas de habilidades, los patrones de orquestación, los frameworks (smolagents y LangGraph), la evaluación y la seguridad. El último capítulo construye un agente de programación que arregla el código de un programa de la tienda.

Todo se programa desde cero en Python, con un bucle de pocas líneas que crece capítulo a capítulo, y con **modelos abiertos y gratuitos**, sin claves de API ni servicios de pago: Qwen3-4B-Instruct-2507 en la GPU gratuita de Colab y, sin GPU, Qwen3-1.7B. Cada tarea se comprueba por cómo queda la tienda, no por lo que dice el agente, y cada cifra del libro sale de un experimento que puedes repetir en el cuaderno del capítulo.

Forma parte de la colección **IA en práctica**: libros prácticos de inteligencia artificial con experimentos propios, un cuaderno y un vídeo en cada capítulo.

> *Prefer English?* The English edition, **Agents I: Foundations**, is in the [`en/` folder](./en/).

---

## Capítulos

Cada capítulo tiene su cuaderno en Google Colab y su vídeo, con Robotín y el autor. Todos los vídeos están en la [lista de reproducción de YouTube](https://www.youtube.com/playlist?list=PLIH7uNV0bGI0).

| Cap. | Título | Cuaderno | Vídeo |
|------|--------|----------|-------|
| 1 | El bucle del agente | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/1_El_bucle_del_agente.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=vlFfWnkSiA8&list=PLIH7uNV0bGI0) |
| 2 | Usar herramientas | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/2_Usar_herramientas.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=1hUKQsM-uy4&list=PLIH7uNV0bGI0) |
| 3 | Planificar y ejecutar | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/3_Planificar_y_ejecutar.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=Gc8eE8cfuAE&list=PLIH7uNV0bGI0) |
| 4 | Reflexión y autocorrección | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/4_Reflexion_y_autocorreccion.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=Eagf2B42ouM&list=PLIH7uNV0bGI0) |
| 5 | Explorar alternativas: árboles de pensamientos | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/5_Explorar_alternativas.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=uqOJlfHcRPI&list=PLIH7uNV0bGI0) |
| 6 | Memoria | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/6_Memoria.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=KCyBI-gnyco&list=PLIH7uNV0bGI0) |
| 7 | Bibliotecas de habilidades | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/7_Bibliotecas_de_habilidades.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=LyvmI9Ga0fo&list=PLIH7uNV0bGI0) |
| 8 | Patrones de flujo de trabajo y orquestación | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/8_Patrones_de_flujo.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=ZkiAg9OwYmM&list=PLIH7uNV0bGI0) |
| 9 | Frameworks de agentes comparados | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/9_Frameworks_de_agentes.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=jBvdH_uD12M&list=PLIH7uNV0bGI0) |
| 10 | Evaluar agentes | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/10_Evaluar_agentes.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=FrvyoAFtk50&list=PLIH7uNV0bGI0) |
| 11 | Fallos, inyección de instrucciones y observabilidad | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/11_Inyeccion_y_observabilidad.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=XBZZJFmDmMM&list=PLIH7uNV0bGI0) |
| 12 | Proyecto: un agente de programación en terminal | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HernanDiaz/ai-agents-foundations/blob/main/cuadernos/12_Agente_de_programacion.ipynb) | [![Ver en YouTube](https://img.shields.io/badge/YouTube-Ver%20v%C3%ADdeo-red?logo=youtube)](https://www.youtube.com/watch?v=xB9A9Lu6xV4&list=PLIH7uNV0bGI0) |

---

## Cómo usar los cuadernos

- Pulsa **Abrir en Colab** y ejecuta las celdas en orden. La primera celda instala las versiones de las bibliotecas con las que se comprobó el libro.
- Activa la GPU gratuita: *Entorno de ejecución → Cambiar tipo de entorno de ejecución → GPU T4*. El modelo ocupa unos 8 GB y la primera vez tarda unos minutos en descargarse. Sin GPU, los cuadernos eligen solos Qwen3-1.7B, más pequeño y más lento, que falla bastante más como agente.
- Los cuadernos descargan solos los datos de la carpeta `datos/` la primera vez.
- En una T4, los cuadernos tardan desde unos veinte minutos hasta más de una hora. Las cifras pueden variar un poco con otra GPU u otras versiones de las bibliotecas.

---

## Estructura del repositorio

```
ai-agents-foundations/
├── cuadernos/      ← Un cuaderno por capítulo
├── datos/          ← La tienda: pedidos, almacén, catálogo y el programa del capítulo 12
├── cuaderno/N/     ← Los enlaces del libro a cada cuaderno en Colab
└── video/N/        ← Los enlaces del libro al vídeo de cada capítulo
```

---

## Datos

Ciclos Norte y todos sus datos son inventados. Las herramientas del agente trabajan sobre una copia de la tienda que se reinicia en cada prueba, así que puedes equivocarte sin consecuencias.

| Archivo | Contenido | Capítulos |
|---------|-----------|-----------|
| `pedidos.json` | Los diez pedidos de la tienda, con su cliente, productos, estado y fechas | 1 a 4 y 6 a 11 |
| `existencias.json` | Las unidades de cada producto por talla y las fechas de reposición | 1 a 11 |
| `catalogo.json` | 40 productos con categoría, precio y descripción | 2 a 11 |
| `proyecto_devoluciones/` | El pequeño programa de devoluciones, con sus pruebas, que arregla el agente | 12 |
| `pruebas_ocultas/` | Las pruebas que el agente no ve, para comprobar si arregla el fallo de verdad | 12 |

---

<!-- serie:inicio -->
## La serie

Este libro forma parte del itinerario **Aplicaciones con LLM** de la colección **IA en práctica**. Cada libro se puede leer por separado, pero este es el orden recomendado, del primer programa con un modelo de lenguaje a los equipos de agentes. Después, **IA en producción** enseña a servir, medir y vigilar una aplicación así cuando llegan los clientes.

| N.º | Libro | Código | Amazon |
|---|---|---|---|
| 5 | Ingeniería de aplicaciones con modelos de lenguaje | [llm-engineering](https://github.com/HernanDiaz/llm-engineering) | [Tapa blanda](https://www.amazon.es/dp/B0HMXCBCTN) · [Kindle](https://www.amazon.es/dp/B0HMXG3NXM) |
| 6 | Herramientas, MCP y skills | [ai-tools-mcp-skills](https://github.com/HernanDiaz/ai-tools-mcp-skills) | [Tapa blanda](https://www.amazon.es/dp/B0HPDMVMHN) · [Kindle](https://www.amazon.es/dp/B0HPB8LGLC) |
| 7 | **Agentes I: fundamentos** (este libro) | [ai-agents-foundations](https://github.com/HernanDiaz/ai-agents-foundations) | [Tapa blanda](https://www.amazon.es/dp/B0HNJPT51T) · [Kindle](https://www.amazon.es/dp/B0HNHBBPXW) |
| 8 | Agentes II: trabajar con agentes en proyectos reales | [ai-agents-real-projects](https://github.com/HernanDiaz/ai-agents-real-projects) | [Tapa blanda](https://www.amazon.es/dp/B0HR1DYMHW) · [Kindle](https://www.amazon.es/dp/B0HQZQT9XL) |
| 9 | Sistemas multiagente | [multi-agent-systems](https://github.com/HernanDiaz/multi-agent-systems) | [Tapa blanda](https://www.amazon.es/dp/B0HVR3KJ9Q) · [Kindle](https://www.amazon.es/dp/B0HVR7HGFK) |
| 15 | IA en producción | [llm-in-production](https://github.com/HernanDiaz/llm-in-production) | [Tapa blanda](https://www.amazon.es/dp/B0HXQ4W7Q4) · [Kindle](https://www.amazon.es/dp/B0HXN3JYLL) |

¿Te ha servido el libro? Una reseña sincera en Amazon, aunque sea de dos líneas, ayuda mucho a que lo encuentren otros lectores: [escribir una reseña](https://www.amazon.es/review/create-review/?asin=B0HNHBBPXW).

---

<!-- serie:fin -->

## El autor

**Hernán Díaz Rodríguez** es profesor del Departamento de Ciencias de la Computación e Inteligencia Artificial de la **Universidad de Oviedo**, donde se doctoró en Informática. Trabajó cinco años como ingeniero de software en el **CERN**.

[LinkedIn](https://www.linkedin.com/in/hernandiazrodriguez) · [Correo](mailto:hernan.diaz.rodriguez@gmail.com) · [Página de autor en Amazon](https://www.amazon.es/Hernan-Diaz-Rodriguez/e/B0GD8JQ9JB)

---

## Licencia

Este material se distribuye bajo la licencia [Creative Commons Reconocimiento-NoComercial 4.0 Internacional (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/deed.es): se puede usar y adaptar para docencia y estudio citando al autor, pero no con fines comerciales.

Los modelos que usan los cuadernos tienen sus propias licencias: Qwen3 (Apache 2.0) y multilingual-e5-base (MIT). smolagents y LangGraph se distribuyen con licencia Apache 2.0 y MIT, respectivamente.

## Cómo citar

```bibtex
@book{diazrodriguez2026agentes,
  author    = {Hern{\'a}n D{\'\i}az Rodr{\'\i}guez},
  title     = {Agentes I: fundamentos. Construir agentes con modelos de lenguaje abiertos en Python, desde el bucle hasta un agente de programaci{\'o}n},
  year      = {2026},
  publisher = {Publicaci{\'o}n independiente},
  url       = {https://github.com/HernanDiaz/ai-agents-foundations}
}
```
