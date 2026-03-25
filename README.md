# Miner Visualizer

Extrae las palabras más usadas en nombres de funciones de repositorios Python y Java de GitHub, y las muestra en un gráfico en tiempo real.


## Cómo ejecutar

```bash
docker compose up --build
```

Luego abrí el navegador en **http://localhost:5000**

## Cómo funciona

- El **Miner** clona repositorios desde una lista en `data/repos.csv`, extrae los nombres de funciones y guarda las palabras más frecuentes.
- El **Visualizer** lee esos datos y muestra un gráfico actualizado en tiempo real.

