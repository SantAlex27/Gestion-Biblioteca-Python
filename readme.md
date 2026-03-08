# Sistema de Gestión de Biblioteca Digital

Este proyecto consiste en un sistema de gestión de biblioteca desarrollado en **Python**, aplicando los conceptos de **Programación Orientada a Objetos (POO)** y una **arquitectura por capas** (modelos y servicios).

## Objetivo
Desarrollar una solución estructurada que separe correctamente la lógica del negocio de la ejecución del programa, utilizando colecciones de datos eficientes para el manejo de información.

## Estructura del Proyecto
El sistema sigue una arquitectura de carpetas organizada de la siguiente manera:

- biblioteca_app: Carpeta principal del paquete.
  - modelos: Clases que representan las entidades del sistema (`Libro`, `Usuario`).
  - servicios: Lógica de negocio y gestión de colecciones (`BibliotecaServicio`).
- main.py: Punto de entrada interactivo para el usuario.

## Requisitos Técnicos Implementados
Se han utilizado diversas colecciones de Python para cumplir con los requerimientos específicos:

* **Tuplas**: Para almacenar el título y autor de los libros (datos inmutables).
* **Listas**: Para gestionar los libros prestados a cada usuario.
* **Diccionarios**: Para el almacenamiento rápido de libros disponibles mediante su ISBN.
* **Conjuntos (Sets)**: Para garantizar que los IDs de los usuarios sean únicos y evitar duplicados.

## Funcionalidades
1.  Añadir y quitar libros del catálogo.
2.  Registro y baja de usuarios.
3.  Préstamo y devolución de ejemplares.
4.  Búsqueda avanzada por título, autor o categoría.
5.  Listado personalizado de libros por usuario.

---
**Autor:** Santiago Vaca
**Institución:** Universidad Estatal Amazónica (UEA)  
**Carrera:** Tecnologías de la Información