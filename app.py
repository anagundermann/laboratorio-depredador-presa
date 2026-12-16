"""Aplicacion independiente del laboratorio Depredador-Presa.

Reutiliza la pagina, los modelos, los componentes y los estilos de
Sistemas Dinamicos UV. No incluye la introduccion ni la biblioteca de conceptos.
"""

import os

from dash import Dash, html
import dash_bootstrap_components as dbc

from pages import depredador_presa


# Dash carga automaticamente los estilos existentes en assets/.
app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
)
app.title = "Laboratorio de Sistemas Dinámicos | Depredador–Presa"

# Punto de entrada para Gunicorn al desplegar en Render.
server = app.server


app.layout = html.Div(
    className="sd-app",
    children=[
        # Encabezado con el mismo estilo y altura aproximada del original.
        html.Header(
            className="sd-encabezado",
            children=[
                html.Div(
                    className="sd-marca",
                    children=[
                        html.H1(
                            "Laboratorio de Sistemas Dinámicos",
                            className="sd-titulo-app",
                        ),
                    ],
                ),
            ],
        ),
        # Solo se carga la pagina Depredador-Presa, a todo el ancho.
        html.Div(
            className="sd-layout sd-layout-laboratorio",
            children=[
                html.Main(
                    className="sd-contenido",
                    children=depredador_presa.crear_pagina(),
                ),
            ],
        ),
        # Pie con el mismo diseno de tres bloques del proyecto original.
        html.Footer(
            className="sd-footer",
            children=[
                html.Div(
                    className="sd-footer-bloque",
                    children=[
                        html.Strong(
                            "Depredador–Presa · Lotka–Volterra",
                            className="sd-footer-titulo",
                        ),
                        html.Span(
                            "Laboratorio matemático interactivo",
                            className="sd-footer-texto",
                        ),
                    ],
                ),
                html.Div(
                    className="sd-footer-bloque sd-footer-integrantes",
                    children=[
                        html.Strong(
                            "Laboratorio desarrollado por",
                            className="sd-footer-subtitulo",
                        ),
                        html.Span(
                            "Ana Gundermann",
                            className="sd-footer-texto sd-footer-nombres",
                        ),
                    ],
                ),
                html.Div(
                    className="sd-footer-bloque sd-footer-final",
                    children=[
                        html.Strong(
                            "Universidad de Valparaíso",
                            className="sd-footer-subtitulo",
                        ),
                        html.Span(
                            "Parte de Sistemas Dinámicos UV · 2026",
                            className="sd-footer-texto",
                        ),
                    ],
                ),
            ],
        ),
    ],
)


# Conserva todos los callbacks del laboratorio: modelos, graficos,
# animacion, controles y modales. No registra los de otras paginas.
depredador_presa.registrar_callbacks(app)


if __name__ == "__main__":
    app.run(
        debug=False,
        host="127.0.0.1",
        port=int(os.environ.get("PORT", "8083")),
    )
