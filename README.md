# Laboratorio Depredador–Presa

Laboratorio matemático interactivo desarrollado en Python con Dash para explorar la dinámica de dos poblaciones mediante los modelos de Lotka–Volterra clásico y con crecimiento logístico de las presas. Integra simulación numérica, visualizaciones interactivas, análisis cuantitativo y fundamentos matemáticos en una misma aplicación web.

**[Explorar el laboratorio en línea](https://laboratorio-depredador-presa.onrender.com/)** · [Proyecto original: Sistemas Dinámicos UV](https://github.com/anagundermann/sistemas-dinamicos-uv)

> No requiere instalación para utilizar la versión en línea. La primera apertura puede tardar unos segundos adicionales si el servidor se encuentra inactivo. Se recomienda utilizar el modo pantalla completa para aprovechar el espacio de trabajo.

## Autoría y contexto académico

**Desarrollo del laboratorio y adaptación como aplicación independiente:** Ana Gundermann.

**Universidad de Valparaíso**  
**Carrera:** Ingeniería Civil Matemática  
**Asignatura:** IECD-421 — Visualización de Datos  
**Profesor:** Nicolás Rivera  
**Semestre:** Segundo semestre de 2026

El laboratorio forma parte del proyecto académico [Sistemas Dinámicos UV](https://github.com/anagundermann/sistemas-dinamicos-uv), desarrollado en conjunto por Macarena Valdebenito, Fabián Zanetta y Ana Gundermann. Este repositorio contiene exclusivamente el laboratorio Depredador–Presa y su adaptación para ejecución y publicación independientes.

## Objetivo

Facilitar la comprensión de los sistemas dinámicos no lineales mediante la exploración de la relación entre los parámetros de un modelo, sus condiciones iniciales, las trayectorias de sus soluciones y el comportamiento cualitativo de sus equilibrios.

La aplicación tiene un propósito educativo y está dirigida a estudiantes y personas interesadas en las matemáticas aplicadas, las ecuaciones diferenciales y la simulación numérica.

## Modelos matemáticos

### 1. Lotka–Volterra clásico

Describe la interacción entre una población de presas y una de depredadores, suponiendo crecimiento exponencial de las presas en ausencia de depredación.

$$
\begin{aligned}
\frac{dx}{dt} &= \alpha x - \beta xy, \\
\frac{dy}{dt} &= \delta xy - \gamma y.
\end{aligned}
$$

Permite estudiar las oscilaciones poblacionales, las órbitas cerradas y el equilibrio de coexistencia, que corresponde a un centro para parámetros positivos.

### 2. Lotka–Volterra con crecimiento logístico

Incorpora una capacidad de carga $K$ que limita el crecimiento de las presas y permite estudiar diferentes comportamientos dinámicos, incluyendo la convergencia hacia un equilibrio de coexistencia o la desaparición de los depredadores.

$$
\begin{aligned}
\frac{dx}{dt} &= \alpha x\left(1-\frac{x}{K}\right)-\beta xy, \\
\frac{dy}{dt} &= \delta xy - \gamma y.
\end{aligned}
$$

La coexistencia positiva requiere $K > \gamma/\delta$.

### Variables y parámetros

| Símbolo | Interpretación |
| --- | --- |
| $x(t)$ | Población de presas |
| $y(t)$ | Población de depredadores |
| $\alpha$ | Tasa de crecimiento de las presas |
| $\beta$ | Coeficiente de depredación |
| $\gamma$ | Tasa de mortalidad de los depredadores |
| $\delta$ | Coeficiente de crecimiento de los depredadores asociado a la interacción con las presas |
| $K$ | Capacidad de carga de las presas (modelo logístico) |

## Funcionalidades

- **Simulación interactiva:** selección del modelo, modificación de parámetros y condiciones iniciales.
- **Visualización coordinada:** evolución temporal de las poblaciones y trayectoria en el plano de fases.
- **Animación:** reproducción, pausa, reinicio y seis velocidades, con indicadores poblacionales y guías sincronizadas.
- **Análisis cuantitativo:** evaluación de tasas de variación, máximos y mínimos locales, ciclos, períodos y desfases cuando corresponde al comportamiento de la solución.
- **Equilibrios y estabilidad:** análisis de puntos de equilibrio, matriz jacobiana, autovalores y clasificación del comportamiento local.
- **Trayectorias y oscilaciones:** interpretación de las soluciones y de sus diferencias entre ambos modelos.
- **Ecosistema y modelo matemático:** recursos explicativos que relacionan la interpretación ecológica con las ecuaciones diferenciales.
- **Pantalla completa:** bienvenida opcional y acceso permanente a este modo durante la exploración.

## Métodos numéricos

Ambos modelos se resuelven mediante integración numérica de ecuaciones diferenciales ordinarias en Python.

| Modelo | Método |
| --- | --- |
| Lotka–Volterra clásico | RK45 adaptativo mediante `scipy.integrate.solve_ivp` |
| Lotka–Volterra logístico | RK45 adaptativo mediante `scipy.integrate.solve_ivp` |

Se utiliza una malla de salida de 801 puntos temporales por defecto, con tolerancia relativa `rtol=1e-8` y tolerancia absoluta `atol=1e-10`. La malla de salida no representa el paso interno del integrador, que se adapta durante la resolución.

Los extremos locales de las series se detectan numéricamente mediante herramientas de `scipy.signal`. Las métricas y visualizaciones se construyen a partir de las soluciones obtenidas y del análisis matemático correspondiente a cada modelo.

## Arquitectura y optimización del rendimiento

La aplicación separa la resolución numérica de la reproducción gráfica:

```mermaid
flowchart LR
    A[Parámetros y condiciones iniciales] --> B[Python · SciPy]
    B --> C[Solución numérica]
    C --> D[dcc.Store en el navegador]
    D --> E[JavaScript · clientside callbacks]
    E --> F[Gráficos Plotly e indicadores sincronizados]
```

Python conserva la integración de las ecuaciones diferenciales y el análisis matemático. Los resultados de la simulación se transfieren al navegador mediante componentes `dcc.Store` de Dash.

La reproducción utiliza **clientside callbacks de Dash**, implementados en JavaScript, para actualizar los gráficos y los indicadores sin realizar una solicitud al servidor Python por cada fotograma. El avance de la animación se determina a partir del tiempo transcurrido.

Esta separación se incorporó al adaptar el laboratorio para su publicación web, con el propósito de reducir la latencia, mejorar la fluidez y disminuir la carga sobre el servidor, sin sustituir el método de resolución numérica ni modificar los modelos.

## Tecnologías utilizadas

| Tecnología | Aplicación en el laboratorio |
| --- | --- |
| Python 3.12 | Lógica de la aplicación y cálculo científico |
| Dash | Estructura de la aplicación, componentes y callbacks |
| Plotly | Visualización interactiva de series temporales y planos de fases |
| NumPy y SciPy | Cálculo numérico, integración de EDO y detección de extremos |
| Dash Bootstrap Components | Componentes de interfaz |
| JavaScript | Animación, callbacks del lado del cliente y pantalla completa |
| CSS y SVG | Presentación visual y elementos gráficos |
| Gunicorn | Servidor WSGI para el despliegue |
| Git y GitHub | Control de versiones y repositorio de código |
| Render | Alojamiento de la aplicación web |
| Ruff | Revisión estática y formato del código Python |

## Estructura del repositorio

```text
laboratorio-depredador-presa/
├── app.py
├── assets/
│   ├── animacion-lv.js
│   ├── zz-pantalla-completa-lv.js
│   ├── zz-pantalla-completa-lv.css
│   └── ...
├── components/
│   ├── analisis_cuantitativo_lv.py
│   ├── barra_animacion_lv.py
│   ├── ecosistema_lv.py
│   ├── equilibrios_estabilidad_lv.py
│   ├── modelo_matematico_lv.py
│   └── trayectorias_oscilaciones_lv.py
├── models/
│   ├── modelo_lotka_volterra.py
│   └── modelo_lotka_logistico.py
├── pages/
│   └── depredador_presa.py
├── .gitignore
├── .python-version
├── requirements.txt
└── README.md
```

Los modelos numéricos, los componentes de análisis, la composición de la página y los recursos visuales se mantienen en módulos diferenciados. Se omiten del esquema los archivos auxiliares y los restantes estilos e ilustraciones de `assets/`.

## Instalación y ejecución local

Se recomienda utilizar **Python 3.12**, versión configurada para el despliegue de este repositorio.

Clonar el repositorio:

```bash
git clone https://github.com/anagundermann/laboratorio-depredador-presa.git
cd laboratorio-depredador-presa
```

Crear y activar un entorno virtual en Windows (PowerShell):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Instalar las dependencias y ejecutar:

```bash
python -m pip install -r requirements.txt
python app.py
```

Abrir en el navegador: [http://127.0.0.1:8083/](http://127.0.0.1:8083/).

Para detener la aplicación, presionar `Ctrl + C` en la terminal.

## Despliegue web

La versión independiente está alojada en Render como un servicio web Python, conectado a la rama `main` del repositorio.

| Configuración | Valor |
| --- | --- |
| Entorno | Python 3.12 |
| Comando de construcción | `pip install -r requirements.txt` |
| Comando de inicio | `gunicorn app:server --bind 0.0.0.0:$PORT` |

El punto de entrada WSGI se expone mediante `server = app.server` en `app.py`. No es necesario ejecutar Gunicorn para utilizar la aplicación localmente en Windows.

## Calidad del código

El código Python se revisa y formatea mediante Ruff. Para reproducir estas comprobaciones en un entorno de desarrollo:

```bash
python -m pip install ruff
python -m ruff check .
python -m ruff format --check .
```

Ruff no es una dependencia necesaria para ejecutar la aplicación publicada. Estas comprobaciones estáticas complementan las pruebas funcionales de ambos modelos, los gráficos y los controles de animación; no sustituyen la validación matemática ni las pruebas de interacción.

## Alcance y limitaciones

- Las poblaciones y parámetros representan escenarios simulados, no observaciones de un ecosistema real.
- Los modelos utilizan hipótesis simplificadas de crecimiento e interacción entre poblaciones; no están calibrados con datos ecológicos empíricos.
- Las métricas de la simulación dependen de los parámetros, las condiciones iniciales y el intervalo temporal observado. No todos los escenarios presentan ciclos o extremos detectables.
- Los resultados numéricos son aproximaciones de las soluciones de las ecuaciones diferenciales.
- El laboratorio es una herramienta educativa y no debe interpretarse como un sistema de predicción ecológica real.

## Referencias

### Fundamentos matemáticos

- [Lotka (1920): oscilaciones en sistemas biológicos](https://doi.org/10.1073/pnas.6.7.410)
- [Volterra (1926): fluctuaciones de poblaciones](https://doi.org/10.1038/118558a0)
- [Murray: *Mathematical Biology I* — modelos poblacionales, equilibrios y oscilaciones](https://doi.org/10.1007/b98868)
- [Becker y Leopold-Wildburger (2020): modelos depredador–presa con crecimiento logístico](https://doi.org/10.1007/s10100-019-00656-7)
- [Strogatz: *Nonlinear Dynamics and Chaos* — equilibrios, estabilidad y plano de fases](https://www.routledge.com/Nonlinear-Dynamics-and-Chaos/Strogatz/p/book/9780367026509)
- [Kot (2001): ciclos poblacionales y dinámica depredador–presa](https://doi.org/10.1017/CBO9780511608520)

### Documentación técnica

- [Dash](https://dash.plotly.com/)
- [Dash — Clientside callbacks](https://dash.plotly.com/clientside-callbacks)
- [Plotly para Python](https://plotly.com/python/)
- [SciPy — Integración numérica mediante solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html)
- [SciPy — Detección de máximos locales mediante find_peaks](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.find_peaks.html)
- [MDN — Fullscreen API](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API)
- [Render — Documentación](https://render.com/docs)
- [Ruff — Documentación](https://docs.astral.sh/ruff/)

## Uso de inteligencia artificial

Se utilizaron herramientas de inteligencia artificial para buscar ideas, comprender documentación, generar o corregir código, mejorar el diseño de la aplicación y apoyar su optimización técnica.

Las decisiones principales del laboratorio, el funcionamiento del código y los resultados obtenidos se revisaron durante el desarrollo, con el propósito de verificar que la aplicación cumpla con los objetivos y funcionalidades descritos.
