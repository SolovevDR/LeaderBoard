FROM python:3.13-slim

WORKDIR /app

ENV PIP_BREAK_SYSTEM_PACKAGES=1
COPY backend.requirements.txt .
RUN pip install --no-cache-dir -r backend.requirements.txt

COPY src models.py /app/

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
