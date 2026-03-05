# Todo Verde CRM - AI Sidecar Engine 🌿🤖

Este es el motor de Inteligencia Artificial desarrollado en Python con **FastAPI** para el ecosistema **Todo Verde CRM**.

Su función principal es actuar como un **Sidecar de Inferencia**, transformando datos textuales de visitas botánicas en representaciones matemáticas (vectores) para habilitar búsquedas semánticas avanzadas.

---

## 🚀 Tecnologías Core

- **FastAPI**: framework web asíncrono de alto rendimiento.
- **Sentence-Transformers**: inferencia local del modelo `all-MiniLM-L6-v2`.
- **Supabase (pgvector)**: almacenamiento y búsqueda por similitud del coseno en PostgreSQL.
- **Pydantic v2**: validación estricta de esquemas y configuración de entorno.

---

## 🏗️ Arquitectura de Datos (RAG Flow)

El motor opera bajo un flujo de **Generación Aumentada por Recuperación (RAG)**:

1. **Ingesta**: recibe notas de visitas mediante un endpoint seguro.
2. **Vectorización**: el modelo local proyecta el texto en un espacio latente de **384 dimensiones**.
3. **Persistencia**: los embeddings se almacenan en Supabase utilizando el tipo de dato `vector`.
4. **Recuperación**: ejecuta búsquedas semánticas mediante **similitud del coseno** vía RPC en la base de datos.

---

## 🛠️ Instalación y Configuración

### Requisitos previos

- **Python 3.12.x**
- Extensión **pgvector** activada en tu instancia de Supabase

### Setup del entorno

1. **Clonar el repositorio**
2. **Crear y activar el entorno virtual**

#### En Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### En Linux / macOS

```bash
python -m venv .venv
source .venv/bin/activate
```

3. **Instalar dependencias**

```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**

Creá un archivo `.env` en la raíz del proyecto con el siguiente contenido:

```env
SUPABASE_URL=https://tu-id-proyecto.supabase.co
SUPABASE_SERVICE_KEY=tu_service_role_key_secreta
```

---

## 🖥️ Ejecución

Para levantar el servidor de desarrollo con hot reload:

```bash
uvicorn app.main:app --reload
```

La documentación interactiva (Swagger UI) estará disponible en:

```text
http://localhost:8000/docs
```

---

## 🛡️ Seguridad y Privilegios

Este servicio utiliza la `service_role_key` para **bypassear RLS (Row Level Security)** y permitir mutaciones internas del sistema.

> **Advertencia**  
> No expongas este servicio directamente a la red pública sin un gateway, proxy o mecanismo de autenticación servicio a servicio.

---

## 📈 Roadmap

- [x] Fase 1: Setup de infraestructura y singleton de ML
- [x] Fase 2: Pipeline de upsert de embeddings
- [x] Fase 3: Motor de búsqueda semántica (RPC)
- [ ] Fase 4: Integración de generación de reportes con LLM

---

## 📌 Propósito dentro del ecosistema Todo Verde CRM

Este servicio forma parte de la arquitectura de **Todo Verde CRM** y permite convertir observaciones de visitas, notas técnicas y datos botánicos en embeddings reutilizables para:

- búsqueda semántica de visitas anteriores,
- recuperación de contexto técnico,
- asistencia futura con LLMs,
- generación de reportes enriquecidos a partir de historial real.

---

## 🔮 Próximos pasos sugeridos

Algunas mejoras naturales para este servicio:

- autenticación interna entre servicios,
- colas para procesamiento asíncrono de embeddings,
- versionado de modelos de embedding,
- observabilidad y métricas,
- integración con generación de respuestas o reportes con LLM.