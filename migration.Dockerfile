FROM python:3.13-slim

WORKDIR /app

ENV PIP_BREAK_SYSTEM_PACKAGES=1
COPY migration.requirements.txt .
RUN pip install --no-cache-dir -r migration.requirements.txt

COPY models.py database /app/

CMD ["alembic", "upgrade", "head"]
