# Comercio Electrónico - Tienda de Celulares (Grupo 2)

## Descripción del sistema
Aplicación web de comercio electrónico especializada en la venta de teléfonos celulares. Permite a los clientes explorar un catálogo organizado por marcas y categorías, revisar fichas técnicas detalladas con disponibilidad en tiempo real, gestionar un carrito de compras y registrar pedidos, además de ofrecer un panel administrativo para controlar inventario y precios.

## Problema que busca resolver
La gestión manual y descentralizada del inventario y ventas de dispositivos móviles genera desactualización de existencias, inconsistencias en las especificaciones técnicas y demoras en el seguimiento de pedidos. Este sistema centraliza la operación en una plataforma web respaldada por una base de datos relacional en la nube.

## Objetivo general
Desarrollar e implementar una aplicación web profesional, segura y responsive para la gestión comercial e inventario de una tienda de celulares, integrando backend en Django, persistencia en Supabase (PostgreSQL), control de versiones en GitHub y despliegue en Render.

## Tecnologías utilizadas
* **Frontend:** HTML5, CSS3 (Flexbox y Grid), JavaScript
* **Backend:** Python 3, Django
* **Base de datos:** PostgreSQL alojada en Supabase
* **Control de versiones:** Git y GitHub
* **Despliegue:** Render

## Estado actual del proyecto
* [x] Diseño e implementación de base de datos relacional en Supabase (8 tablas normalizadas y datos de prueba).
* [x] Configuración de repositorio privado en GitHub, `.gitignore` y estructura profesional del proyecto.
* [x] Desarrollo de modelos, vistas, formularios y plantillas en Django.
* [x] Despliegue en producción mediante Render.

## Link de la pagina web: https://tienda-celulares-proyecto.onrender.com/

## Integrantes (Grupo 2)
* **Rodrigo Alejandro Galeano Baquedano** 
* **Jose Fernando Maradiaga** –
* **Brayan Xavier Espinal** – 
* **Olga Lizeth Romero** – 

## Información básica para ejecutar el proyecto
1. Clonar el repositorio:
   `git clone https://github.com/R0DR1907/Tienda-Celulares-Proyecto-.git`
2. Crear y activar un entorno virtual en la raíz:
   `python -m venv venv`
3. Instalar dependencias:
   `pip install -r requirements.txt`
4. Configurar las variables de entorno tomando como base `.env.example` hacia un archivo `.env` local.
5. Ejecutar el servidor de desarrollo de Django:
   `python manage.py runserver`