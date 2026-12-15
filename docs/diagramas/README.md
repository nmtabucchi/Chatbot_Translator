# Diagramas técnicos — Translator + Corrector

Describen el código del commit `bcb7a53`. Ver también [la arquitectura en texto](../architecture.md).

## 1. Arquitectura

Componentes del sistema y cómo se conectan. El modelo de lenguaje es un servicio externo y no hay base de datos.

![Arquitectura del sistema](arquitectura.svg)

## 2. Flujo de una traducción

Pasos desde que el usuario envía el texto hasta que ve el resultado, con las salidas de error.

![Flujo de una traducción](flujo.svg)

Una excepción en `translate`, `correct` o el servicio termina el flujo: `OpenAIError` responde 502 y cualquier otra, 500.

## 3. Secuencia de `POST /api/translate`

Orden de las llamadas en el camino exitoso. Cada solicitud hace dos llamadas al LLM, en serie.

![Secuencia de POST /api/translate](secuencia.svg)

## 4. Modelos de datos del backend

Modelos Pydantic de la API, estado compartido del grafo y sus relaciones.

![Modelos de datos](clases.svg)
