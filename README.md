# Nutri BB - Sistema Web Local / Render

Sistema web desarrollado con Python Flask para la clínica de nutrición **Nutri BB**.
Permite login local de nutriólogo, registro de pacientes, cálculo automático de IMC,
diagnóstico nutricional, registro de consultas e historial cronológico.

## Tecnologías

- Python 3.11
- Flask
- Gunicorn
- HTML
- CSS
- JavaScript
- JSON
- Git / GitHub
- Render

## Estructura

```txt
nutri_bb_render/
├── app.py
├── requirements.txt
├── Procfile
├── runtime.txt
├── render.yaml
├── README.md
├── .gitignore
├── data/
│   ├── pacientes.json
│   └── consultas.json
├── static/
│   ├── styles.css
│   └── script.js
└── templates/
    ├── login.html
    └── panel.html
```

## Ejecución local

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

En Windows:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abrir:

```txt
http://127.0.0.1:5000
```

## Despliegue en Render

Crear un **Web Service** conectado al repositorio de GitHub.

Configuración recomendada:

```txt
Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app
```

## Nota sobre almacenamiento

El proyecto usa archivos JSON para fines académicos. En Render Free, el almacenamiento local puede reiniciarse cuando el servicio se redepliega o reinicia. Para una versión productiva real se recomienda usar una base de datos persistente.

## Funcionalidades

1. Login de nutriólogo mediante sesión Flask.
2. Protección de ruta `/panel`.
3. Registro de pacientes.
4. Cálculo automático de IMC.
5. Diagnóstico automático.
6. Registro de consultas clínicas.
7. Historial ordenado del más reciente al más antiguo.
8. Actualización del historial sin recargar manualmente la página.

## Autor

Brandon Bernal
