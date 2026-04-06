# Inbox Propietario — Cómo leer tus resultados

Aquí encontrarás los resultados de todas las tareas completadas por el equipo.

## Estructura de cada entrega

Cada tarea completada genera una subcarpeta con este formato:

```
[YYYY-MM-DD] Nombre de la tarea/
├── RESULTADO.md           ← Resumen de lo realizado y decisiones tomadas
├── archivos organizados/  ← Archivos procesados, renombrados o categorizados
└── indice.md              ← Índice con metadatos de cada archivo
```

## Base de datos

Todos los archivos procesados quedan registrados en:
`/Klebher/base_de_datos.db`

Puedes consultarla con cualquier cliente SQLite para buscar, filtrar y explorar por categoría, fecha, tipo de archivo o agente responsable.

## Estado de tareas

| Estado | Significado |
|--------|-------------|
| En proceso | El equipo está trabajando en ello |
| Completado | Resultado disponible en esta carpeta |
| Requiere atención | El equipo necesita más información |
