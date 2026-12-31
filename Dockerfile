FROM python:3.12-slim
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
WORKDIR /app
COPY wellbeing_tracker /app/wellbeing_tracker
COPY migrations /app/migrations
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "wellbeing_tracker:app"]