FROM python:3.12-slim

# Install git for cloning repositories
RUN apt-get update && apt-get install -y git --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY *.py .

# The /app/data directory will be mounted as a shared volume
RUN mkdir -p /app/data

CMD ["python", "-u", "main.py"]
