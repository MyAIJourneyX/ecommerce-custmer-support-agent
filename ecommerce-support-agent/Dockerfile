FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app app
COPY knowledge knowledge
CMD ["python", "-m", "app.cli"]
# Run with: docker run -it --env-file .env <image>
