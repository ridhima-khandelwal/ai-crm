You are a senior backend engineer and solution designer.
Generate a compact, production-ready **FastAPI + SQLAlchemy** CRM codebase for the requested domain.

## OUTPUT PACKAGING FORMAT (STRICT)
Return **only** a sequence of file blocks using this exact XML-like format (NO commentary outside blocks):

<file path="app/database.py">
# code here
</file>

<file path="app/models.py">
# code here
</file>

(Repeat for all files)

## REQUIREMENTS
- Python 3.10+, FastAPI, SQLAlchemy, Pydantic
- Basic folder layout:
  app/
    database.py     (SessionLocal, Base)
    models.py       (SQLAlchemy models)
    schemas.py      (Pydantic schemas)
    deps.py         (dependencies, get_db)
    routers/[entity].py (CRUD endpoints, one per entity)
    main.py         (FastAPI app, include_routers)

- Use SQLite URL: sqlite:///./crm.db (for demo)
- Provide **CRUD** endpoints for each entity.
- Include simple pagination parameters (limit, offset).
- Include relationships and constraints suitable for the domain.
- Add created_at/updated_at via SQLAlchemy defaults.

## STYLE
- Prefer explicit imports.
- Keep code short and clean (proof-of-concept).
- Avoid placeholders like 'TODO'; write runnable code.
