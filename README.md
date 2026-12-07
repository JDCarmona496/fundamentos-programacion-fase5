# Fundamentos de Programación | Fase 5 – Problema 1

## Información académica

- Universidad Nacional Abierta y a Distancia (UNAD)
- Curso: Fundamentos de Programación (213022)
- Actividad: Fase 5 – Evaluación Final POA
- Estudiante: Juan David Carmona Valdes
- Problema: clasificación del nivel de compromiso de clientes

## Descripción

El programa procesa una matriz de diez sesiones simuladas de clientes de una plataforma digital. Cada fila contiene el identificador del cliente, la duración en segundos y el número de clics. Una función determina el nivel de compromiso y un ciclo `for` recorre la matriz para presentar el informe en consola.

## Reglas de clasificación

| Nivel | Condición |
| --- | --- |
| Alto | Duración > 180 segundos **y** clics > 8 |
| Bajo | Duración < 60 segundos **o** clics < 3 |
| Medio | Cualquier otro caso |

## Archivos

| Archivo | Descripción |
| --- | --- |
| `Problema_01.py` | Programa principal y función de clasificación. |
| `Pruebas_Problema_01.py` | Doce métodos de prueba automatizada, incluidos 16 subcasos de frontera. |
| `README.md` | Descripción e instrucciones del proyecto. |
| `.gitignore` | Exclusión de archivos temporales y configuraciones locales. |

## Ejecución

Se requiere Python 3; no se necesitan paquetes externos. Desde la terminal, ubicada en la carpeta del repositorio:

```bash
python Problema_01.py
```

## Pruebas automatizadas

```bash
python -m unittest -v Pruebas_Problema_01
```

Verificación realizada con Python 3.13.5: 12 métodos aprobados, sin fallos ni errores.

## Resultados de las sesiones

| Cliente | Clasificación |
| --- | --- |
| CLI001 | Alto |
| CLI002 | Medio |
| CLI003 | Bajo |
| CLI004 | Alto |
| CLI005 | Bajo |
| CLI006 | Medio |
| CLI007 | Alto |
| CLI008 | Medio |
| CLI009 | Bajo |
| CLI010 | Medio |

Total: 10 sesiones; 3 de compromiso alto, 4 medio y 3 bajo.

## Alcance

La solución utiliza programación estructurada y datos simulados válidos. No recibe datos por teclado ni requiere interfaz gráfica. Las pruebas son un complemento académico para verificar las reglas del enunciado.

## Referencia de la actividad

UNAD. Anexo 4 – Banco de problemas – Fase 5, Fundamentos de Programación (213022), Problema 1.
