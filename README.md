# FARMABOL - Sistema de Control de Inventarios y Ventas

Este es un sistema funcional desarrollado para la evaluación individual del Hito 4 de Ingeniería de Software II. El sistema permite la gestión de productos, registro de ventas con descuento automático de stock y un dashboard de monitoreo en tiempo real.

## 🚀 Características
- **Autenticación por Roles:** ADMIN (Gestión total) y VENDEDOR (Ventas y Stock).
- **Gestión de Inventario:** CRUD completo de productos farmacéuticos.
- **Registro de Ventas:** Lógica automatizada para cálculo de totales y actualización de inventario.
- **Dashboard Dinámico:** Alertas visuales de stock bajo y métricas de ventas diarias.
- **Análisis de Calidad:** Código validado con Pylint (Rating > 7.5/10).

## 🛠️ Tecnologías
- **Backend/Frontend:** Django 6.0 (Arquitectura MTV).
- **Base de Datos:** SQLite (Desarrollo) / PostgreSQL (Producción).
- **Estilos:** Bootstrap 5 + Custom CSS + Chart.js.

## 📦 Instalación y Uso Local

1. **Clonar el repositorio:**
   ```bash
   git clone <url-del-repositorio>
   cd farmabol_sistema
   ```

2. **Crear y activar entorno virtual:**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar migraciones y cargar datos iniciales:**
   ```bash
   python manage.py migrate
   python setup_initial_data.py
   ```

5. **Iniciar el servidor:**
   ```bash
   python manage.py runserver
   ```
   Acceso: `http://127.0.0.1:8000/`

## 🏛️ Arquitectura
El sistema utiliza el patrón **MTV (Model-Template-View)** de Django. Esta arquitectura permite una clara separación de responsabilidades:
- **Modelos:** Gestión de datos y lógica de negocio (descuento de stock).
- **Templates:** Interfaz de usuario dinámica y responsiva.
- **Views:** Orquestación de datos entre los modelos y la interfaz.

## 📊 Calidad de Código
Se utilizó **Pylint** para el análisis estático, obteniendo una calificación de **7.83/10**, cumpliendo con los estándares de limpieza, documentación (docstrings) y buenas prácticas de Python.
