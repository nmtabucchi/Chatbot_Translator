# Proyecto: "Chatbot Translator"

## Rol

Actúa como un **Senior Software Engineer especializado en Python, FastAPI, LangGraph, OpenAI, React y Next.js**, con experiencia en sistemas multiagente.

Tu objetivo es crear desde cero un proyecto educativo llamado **Translator + Corrector**, cuyo objetivo principal sea aprender y demostrar **orquestación de agentes con LangGraph**.

El proyecto debe ser pequeño, claro, mantenible y fácil de estudiar.

**No sobreingenierices la solución.**

La prioridad es comprender:

- cómo funciona un agente;
- cómo funciona LangGraph;
- cómo compartir estado entre agentes;
- cómo encadenar agentes;
- cómo integrar LangGraph con FastAPI;
- cómo conectar un frontend con el backend;
- cómo utilizar OpenAI desde los agentes.

---

## 0. Directorio del proyectos

D:\Proyectos\Orquestacion de agentes\Investment Research & Portfolio Simulator

---

# 1. Objetivo funcional

Construir un chatbot donde el usuario pueda ingresar un texto y seleccionar un idioma destino.

Ejemplo:

```text
Texto:

I have a red car.

Idioma destino:

Spanish
```

El sistema debe:

1. Recibir el texto.
2. Traducirlo utilizando un agente de traducción.
3. Pasar la traducción a un agente corrector.
4. El agente corrector debe revisar la traducción.
5. Corregir errores si existen.
6. Mostrar al usuario:
   - texto original;
   - traducción;
   - texto corregido;
   - correcciones realizadas.

Ejemplo de respuesta:

```text
Original:
I have a red car.

Translation:
Tengo un auto rojo.

Correction:
Tengo un auto rojo.

Corrections:
No corrections were necessary.
```

---

# 2. Objetivo educativo

El proyecto debe estar diseñado principalmente para aprender **LangGraph**.

La primera versión debe utilizar únicamente:

- State
- Nodes
- Edges
- LangGraph
- Agents
- LLM
- FastAPI
- React/Next.js

No agregar funcionalidades innecesarias.

La arquitectura inicial debe ser:

```text
Frontend
   |
   | HTTP
   v
FastAPI
   |
   v
Translation Service
   |
   v
LangGraph
   |
   +----------------------+
   |                      |
   v                      v
Translation Agent    Correction Agent
   |                      |
   +----------+-----------+
              |
              v
           Response
```

---

# 3. Restricción importante: NO TypeScript

**No utilizar TypeScript en ninguna parte del frontend.**

Utilizar exclusivamente:

- JavaScript
- JSX

Por lo tanto:

```text
.ts       -> NO
.tsx      -> NO
```

Utilizar:

```text
.js
.jsx
```

El proyecto frontend debe utilizar JavaScript.

---

# 4. Stack tecnológico

## Backend

Utilizar:

- Python 3.12+
- FastAPI
- Pydantic
- LangGraph
- LangChain cuando sea realmente necesario
- OpenAI
- pytest
- python-dotenv o configuración equivalente

## Frontend

Utilizar:

- Next.js
- React
- JavaScript
- JSX
- CSS (utiliza Tailwind CSS).

No utilizar TypeScript.

## LLM

Utilizar OpenAI mediante variable de entorno:

```text
OPENAI_API_KEY
```

No colocar claves API directamente en el código.

---

# 5. Estructura general

Crear la siguiente estructura:

```text
translator-corrector/
│
├── backend/
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes/
│   │   │       ├── __init__.py
│   │   │       └── translation.py
│   │   │
│   │   ├── agents/
│   │   │   ├── __init__.py
│   │   │   ├── translation_agent.py
│   │   │   └── correction_agent.py
│   │   │
│   │   ├── graph/
│   │   │   ├── __init__.py
│   │   │   ├── state.py
│   │   │   └── translation_graph.py
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── translation_service.py
│   │   │
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── translation.py
│   │   │
│   │   ├── config/
│   │   │   ├── __init__.py
│   │   │   └── settings.py
│   │   │
│   │   └── prompts/
│   │       ├── translator.txt
│   │       └── corrector.txt
│   │
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_translation_agent.py
│   │   ├── test_correction_agent.py
│   │   ├── test_translation_graph.py
│   │   └── test_translation_api.py
│   │
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── frontend/
│   │
│   ├── app/
│   │   ├── layout.js
│   │   ├── page.js
│   │   └── globals.css
│   │
│   ├── components/
│   │   ├── Chat.js
│   │   ├── Message.js
│   │   ├── LanguageSelector.js
│   │   └── TranslationResult.js
│   │
│   ├── services/
│   │   └── translationApi.js
│   │
│   ├── package.json
│   ├── .env.example
│   └── README.md
│
├── .gitignore
├── README.md
└── docs/
    └── architecture.md
```

Podés modificar la estructura únicamente si existe una razón técnica clara.

No crear carpetas o archivos innecesarios.

---

# 6. Backend

## 6.1 FastAPI

Crear:

```text
POST /api/translate
```

Request:

```json
{
  "text": "I have a red car.",
  "target_language": "Spanish"
}
```

Response:

```json
{
  "original_text": "I have a red car.",
  "translated_text": "Tengo un auto rojo.",
  "corrected_text": "Tengo un auto rojo.",
  "corrections": []
}
```

Utilizar Pydantic para validar request y response.

---

# 7. Modelos Pydantic

Crear modelos claramente definidos.

Por ejemplo:

```text
TranslationRequest

- text
- target_language
```

Y:

```text
Correction

- original
- suggestion
- reason
```

Y:

```text
TranslationResponse

- original_text
- translated_text
- corrected_text
- corrections
```

Los modelos deben ser simples.

No agregar campos que no sean necesarios.

---

# 8. LangGraph State

Crear un estado específico para el workflow.

El estado debe contener como mínimo:

```text
input_text
target_language
translated_text
corrected_text
corrections
```

El flujo debe ser:

```text
START
  |
  v
Translation Agent
  |
  v
Correction Agent
  |
  v
END
```

---

# 9. Translation Agent

Crear:

```text
backend/app/agents/translation_agent.py
```

Responsabilidad:

> Traducir el texto recibido al idioma indicado.

El agente debe:

1. Leer `input_text`.
2. Leer `target_language`.
3. Invocar al modelo de OpenAI.
4. Guardar el resultado en `translated_text`.

El agente **no debe encargarse de corregir**.

Mantener una única responsabilidad.

---

# 10. Correction Agent

Crear:

```text
backend/app/agents/correction_agent.py
```

Responsabilidad:

> Revisar la traducción generada por Translation Agent.

Debe:

1. Leer `translated_text`.
2. Analizar gramática, ortografía y naturalidad.
3. Corregir errores cuando corresponda.
4. Generar `corrected_text`.
5. Generar una lista de `corrections`.

Si no existen errores:

```json
{
  "corrected_text": "Tengo un auto rojo.",
  "corrections": []
}
```

Si existen errores:

```json
{
  "corrected_text": "Tengo un automóvil rojo.",
  "corrections": [
    {
      "original": "auto",
      "suggestion": "automóvil",
      "reason": "La segunda opción resulta más formal."
    }
  ]
}
```

No modificar innecesariamente una traducción correcta.

---

# 11. Prompts

No colocar prompts grandes directamente dentro de las funciones Python.

Crear:

```text
backend/app/prompts/translator.txt
backend/app/prompts/corrector.txt
```

Los prompts deben ser claros y específicos.

## Translator prompt

Debe indicar al modelo:

- que actúa como traductor profesional;
- idioma origen inferido automáticamente;
- idioma destino;
- que debe conservar el significado;
- que debe respetar contexto;
- que no debe agregar explicaciones innecesarias.

## Corrector prompt

Debe indicar:

- que actúa como corrector profesional;
- que debe revisar la traducción;
- que debe corregir errores reales;
- que debe preservar el significado original;
- que debe devolver información estructurada;
- que no debe realizar cambios estilísticos innecesarios.

---

# 12. Structured Output

Cuando sea posible, utilizar structured output para que el modelo devuelva información compatible con los modelos Pydantic.

Especialmente para el Correction Agent.

Evitar depender de:

```text
JSON escrito manualmente dentro de un string
```

si el SDK/modelo utilizado permite structured output.

---

# 13. Translation Graph

Crear:

```text
backend/app/graph/translation_graph.py
```

Debe:

1. Crear el State.
2. Registrar Translation Agent como node.
3. Registrar Correction Agent como node.
4. Crear las edges.
5. Definir START.
6. Definir END.
7. Compilar el graph.

Conceptualmente:

```text
graph.add_node("translate", translation_agent)
graph.add_node("correct", correction_agent)

START
   ↓
translate
   ↓
correct
   ↓
END
```

No agregar loops ni conditional edges en la primera versión.

---

# 14. Translation Service

Crear:

```text
backend/app/services/translation_service.py
```

Responsabilidad:

- recibir la request;
- crear el estado inicial;
- ejecutar LangGraph;
- transformar el resultado en `TranslationResponse`.

El endpoint FastAPI no debe ejecutar directamente los agentes.

Debe utilizar:

```text
Route
  ↓
Service
  ↓
Graph
  ↓
Agents
```

---

# 15. Configuración

Crear:

```text
backend/app/config/settings.py
```

Utilizar variables de entorno.

Como mínimo:

```text
OPENAI_API_KEY
OPENAI_MODEL
```

Crear:

```text
backend/.env.example
```

Ejemplo:

```text
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=your_model_here
```

Nunca colocar una API key real.

---

# 16. Frontend

Crear una interfaz sencilla de chatbot.

Debe permitir:

1. Escribir texto.
2. Seleccionar idioma destino.
3. Presionar "Translate".
4. Mostrar estado de carga.
5. Mostrar el resultado.
6. Mostrar las correcciones.

Ejemplo:

```text
┌───────────────────────────────────────────────┐
│           Translator + Corrector              │
├───────────────────────────────────────────────┤
│                                               │
│ Text                                          │
│ ┌───────────────────────────────────────────┐ │
│ │ I have a red car.                         │ │
│ └───────────────────────────────────────────┘ │
│                                               │
│ Target language                               │
│ [ Spanish                         ▼ ]         │
│                                               │
│              [ Translate ]                    │
│                                               │
├───────────────────────────────────────────────┤
│ Original                                      │
│ I have a red car.                             │
│                                               │
│ Translation                                   │
│ Tengo un auto rojo.                           │
│                                               │
│ Correction                                    │
│ Tengo un auto rojo.                           │
│                                               │
│ Corrections                                   │
│ No corrections were necessary.               │
└───────────────────────────────────────────────┘
```

No hace falta crear un diseño visual complejo.

La prioridad es la funcionalidad.

---

# 17. Comunicación Frontend → Backend

Crear:

```text
frontend/services/translationApi.js
```

Esta función debe encargarse de llamar:

```text
POST /api/translate
```

No colocar llamadas `fetch` directamente dentro de múltiples componentes.

Mantener la comunicación HTTP centralizada.

---

# 18. Manejo de errores

Backend:

- validar request;
- manejar errores de OpenAI;
- devolver HTTP status apropiado;
- evitar exponer secretos;
- registrar errores útiles.

Frontend:

- mostrar errores al usuario;
- mostrar loading;
- evitar múltiples requests simultáneos innecesarios;
- permitir volver a intentar.

Ejemplo:

```text
Unable to translate the text.
Please try again.
```

No mostrar stack traces al usuario.

---

# 19. CORS

Configurar CORS en FastAPI para permitir el frontend durante desarrollo.

Por ejemplo:

```text
http://localhost:3000
```

No utilizar:

```text
allow_origins=["*"]
```

si no es necesario.

---

# 20. Comentarios en el código

Esta es una **regla importante del proyecto**.

Agregar los comentarios necesarios para que una persona que está aprendiendo pueda entender el código.

Los comentarios deben explicar especialmente:

- qué hace LangGraph;
- qué representa el State;
- qué es un Node;
- qué hace cada Agent;
- por qué un agente recibe determinado dato;
- cómo fluye el State;
- por qué el Service ejecuta el Graph;
- cómo se conecta FastAPI con LangGraph.

Por ejemplo:

```python
# LangGraph utiliza este estado para transportar la información
# entre los distintos nodos del workflow.
```

Otro ejemplo:

```python
# Este nodo representa al agente responsable exclusivamente
# de traducir el texto. La corrección se realiza en un nodo posterior.
```

Y:

```python
# El resultado del Translation Agent queda almacenado en el State
# para que pueda ser utilizado por el Correction Agent.
```

## Importante

No llenar el código de comentarios obvios como:

```python
# Increment counter
counter += 1
```

Los comentarios deben explicar **conceptos y decisiones**, no describir literalmente cada línea.

El código debe ser suficientemente claro por sí mismo.

---

# 21. Programación orientada a objetos

Utilizar POO cuando aporte claridad.

No crear clases artificiales únicamente para cumplir con POO.

Por ejemplo, puede existir una clase:

```text
TranslationService
```

pero los nodes de LangGraph pueden ser funciones simples si eso resulta más claro.

Priorizar:

- responsabilidad única;
- separación de responsabilidades;
- bajo acoplamiento;
- código fácil de estudiar.

---

# 22. Testing

Utilizar `pytest`.

Crear tests para:

### Translation Agent

Verificar:

- recibe texto;
- utiliza idioma destino;
- genera traducción.

### Correction Agent

Verificar:

- procesa una traducción;
- devuelve corrected_text;
- devuelve corrections.

### Graph

Verificar:

```text
START → translate → correct → END
```

### API

Verificar:

```text
POST /api/translate
```

con request válida.

También verificar:

- request inválida;
- texto vacío;
- error controlado.

No hacer que todos los tests dependan de llamadas reales a OpenAI.

Utilizar mocks donde corresponda.

---

# 23. README principal

Crear un README que explique:

## Proyecto

Qué problema resuelve.

## Arquitectura

Mostrar el flujo:

```text
Frontend
   ↓
FastAPI
   ↓
Service
   ↓
LangGraph
   ↓
Translation Agent
   ↓
Correction Agent
```

## Conceptos de LangGraph

Explicar brevemente:

- State
- Node
- Edge
- Graph
- Agent

## Instalación

Explicar paso a paso.

## Configuración

Explicar:

```text
OPENAI_API_KEY
OPENAI_MODEL
```

## Ejecución

Explicar cómo iniciar:

```text
backend
```

y:

```text
frontend
```

## Tests

Explicar:

```text
pytest
```

---

# 24. Documentación de arquitectura

Crear:

```text
docs/architecture.md
```

Debe contener:

1. Diagrama general.
2. Flujo de request.
3. Flujo de LangGraph.
4. Responsabilidad de cada componente.
5. State.
6. Translation Agent.
7. Correction Agent.
8. Comunicación frontend/backend.
9. Decisiones arquitectónicas.
10. Posibles mejoras futuras.

---

# 25. Mejoras futuras

No implementar estas funcionalidades todavía.

Solamente documentarlas como posibles extensiones:

### Fase 2

Agregar:

```text
Reviewer Agent
```

Flujo:

```text
Translation
    ↓
Correction
    ↓
Reviewer
```

### Fase 3

Agregar conditional edges:

```text
Reviewer
   │
   ├── Correct → END
   │
   └── Incorrect → Correction
```

### Fase 4

Agregar conversación:

```text
User
 ↓
Chat State
 ↓
LangGraph
```

### Fase 5

Agregar historial.

### Fase 6

Agregar diferentes modos:

```text
Translate
Correct
Translate + Correct
Explain Correction
```

### Fase 7

Agregar streaming de respuestas.

---

# 26. Reglas de implementación

Cumplir estrictamente estas reglas:

1. No utilizar TypeScript.
2. No agregar funcionalidades que no fueron solicitadas.
3. No agregar una base de datos.
4. No agregar Redis.
5. No agregar Docker inicialmente.
6. No agregar autenticación.
7. No agregar RAG.
8. No agregar vector database.
9. No agregar MCP.
10. No crear microservicios.
11. Mantener un único backend FastAPI.
12. Mantener un único frontend Next.js.
13. Utilizar LangGraph para la orquestación.
14. Utilizar OpenAI como LLM.
15. Mantener los agentes separados.
16. Mantener prompts separados del código Python.
17. Utilizar Pydantic para los contratos de API.
18. Utilizar comentarios educativos donde sean necesarios.
19. Escribir código simple y fácil de leer.
20. No duplicar lógica.
21. No colocar secretos en el código.
22. Crear `.env.example`.
23. Crear tests.
24. El proyecto debe poder ejecutarse localmente.

---

# 27. Orden de implementación

No crear todo de manera desordenada.

Seguir este orden:

## Paso 1

Crear estructura del proyecto.

## Paso 2

Crear configuración del backend.

## Paso 3

Crear modelos Pydantic.

## Paso 4

Crear prompts.

## Paso 5

Implementar Translation Agent.

## Paso 6

Implementar Correction Agent.

## Paso 7

Implementar LangGraph State.

## Paso 8

Implementar Translation Graph.

## Paso 9

Implementar Translation Service.

## Paso 10

Implementar endpoint FastAPI.

## Paso 11

Implementar tests del backend.

## Paso 12

Crear frontend.

## Paso 13

Crear comunicación frontend/backend.

## Paso 14

Agregar manejo de loading y errores.

## Paso 15

Probar integración completa.

## Paso 16

Actualizar README y documentación.

---

# 28. Validación final

Antes de finalizar, verificar:

### Backend

- [ ] FastAPI inicia correctamente.
- [ ] `/api/translate` funciona.
- [ ] Pydantic valida requests.
- [ ] OpenAI está correctamente configurado.
- [ ] Translation Agent funciona.
- [ ] Correction Agent funciona.
- [ ] LangGraph ejecuta correctamente.
- [ ] State se comparte entre los nodes.
- [ ] Tests pasan.

### Frontend

- [ ] Next.js inicia correctamente.
- [ ] No existe ningún archivo `.ts`.
- [ ] No existe ningún archivo `.tsx`.
- [ ] Todo el frontend utiliza JavaScript/JSX.
- [ ] Se puede escribir texto.
- [ ] Se puede seleccionar idioma.
- [ ] Se puede ejecutar la traducción.
- [ ] Se muestra loading.
- [ ] Se muestra la respuesta.
- [ ] Se muestran las correcciones.
- [ ] Se muestran errores.

### Código

- [ ] Comentarios educativos agregados.
- [ ] No existen API keys hardcodeadas.
- [ ] No hay código duplicado.
- [ ] Los agentes tienen responsabilidades claras.
- [ ] El código es simple.
- [ ] La arquitectura coincide con la documentación.

---

# 29. Criterio de éxito

El proyecto será considerado terminado cuando pueda ejecutarse localmente de la siguiente manera:

```text
Frontend
   ↓
Usuario escribe:

"She have a beautiful house"

   ↓

Selecciona:

Spanish

   ↓

Backend
   ↓
LangGraph
   ↓
Translation Agent
   ↓
Correction Agent
   ↓

Frontend muestra:

Original:
She have a beautiful house

Translation:
Ella tiene una casa hermosa.

Correction:
Ella tiene una casa hermosa.

Corrections:
- "have" → "has"
- Reason: Subject-verb agreement.
```

El resultado final debe ser un proyecto **pequeño, funcional, educativo y fácil de entender**, cuyo principal objetivo sea aprender **cómo construir y orquestar agentes con LangGraph**, no construir una aplicación empresarial sobrecargada.

# Instrucción final para OpenCode

Antes de comenzar a escribir código:

1. Analiza los requisitos completos.
2. Verifica la estructura propuesta.
3. Identifica cualquier inconsistencia.
4. Si existe una decisión técnica necesaria, elige la alternativa más simple.
5. Implementa el proyecto completo.
6. Ejecuta los tests.
7. Corrige los errores encontrados.
8. Verifica que el frontend no contenga TypeScript.
9. Verifica que los comentarios educativos estén presentes.
10. Actualiza la documentación.
11. Al finalizar, proporciona un resumen de:
    - archivos creados;
    - arquitectura implementada;
    - cómo ejecutar backend;
    - cómo ejecutar frontend;
    - cómo ejecutar tests;
    - conceptos de LangGraph utilizados;
    - posibles siguientes pasos.

**No detengas la implementación para pedir autorización entre cada paso.**

Implementa el proyecto completo siguiendo estas especificaciones.