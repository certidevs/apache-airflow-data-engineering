#!/usr/bin/env bash
# Astro CLI para desarrollo local y despliegue con Astronomer: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en datos.

# === Instalar Astro CLI y crear el proyecto ===

# macOS con Homebrew
brew install astro

# Linux
curl -sSL install.astronomer.io | sudo bash -s

# Windows con winget
winget install -e --id Astronomer.AstroCLI

astro version

mkdir brujula-astro && cd brujula-astro
astro dev init --name brujula-astro
ls -la

# === Arrancar con Docker o en modo standalone ===

astro config set dev.mode standalone
astro dev start --wait 3m

# === Probar imports con astro dev parse ===

cp ../brujula-apache-airflow/dags/parte_diario.py dags/
astro dev parse

# === Ejecutar pruebas con astro dev pytest ===

astro config set dev.mode docker
astro dev pytest
