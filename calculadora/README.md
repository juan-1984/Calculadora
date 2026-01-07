Proyecto educativo con control de errores, reintentos y operaciones encadenadas
Este proyecto implementa una calculadora en Python diseñada con un enfoque modular, robusto y orientado a la experiencia del usuario.
Incluye validación de entradas, manejo de excepciones, límite de reintentos y la posibilidad de realizar múltiples operaciones sin reiniciar el programa.

DIAGRAMA DE FLUJO:
                   ┌────────────────────────┐
                   │      INICIO            │
                   └───────────┬────────────┘
                               │
                               ▼
                 ┌──────────────────────────┐
                 │ ¿Primer número válido?    │
                 └───────┬───────────┬──────┘
                         │Sí         │No (3 intentos)
                         ▼           ▼
                ┌──────────────────────────┐
                │ ¿Operador válido?        │
                └───────┬───────────┬──────┘
                        │Sí         │No (3 intentos)
                        ▼           ▼
               ┌──────────────────────────┐
               │ ¿Segundo número válido?   │
               └───────┬───────────┬──────┘
                       │Sí         │No (3 intentos)
                       ▼           ▼
              ┌────────────────────────────┐
              │ ¿Operación válida?         │
              │ (división entre cero?)     │
              └───────┬───────────┬────────┘
                      │Sí         │No
                      ▼           ▼
             ┌──────────────────────────────┐
             │ Mostrar resultado             │
             └───────────┬──────────────────┘
                         │
                         ▼
            ┌───────────────────────────────┐
            │ ¿Desea realizar otra operación?│
            └───────────┬───────────┬───────┘
                        │Sí         │No
                        ▼           ▼
               ┌────────────────┐   ┌──────────┐
               │ Repetir ciclo  │   │   FIN     │
               └────────────────┘   └──────────┘