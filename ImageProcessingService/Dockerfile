FROM python:3.9-slim
WORKDIR /app
COPY base-requirements.txt .
RUN pip install --no-cache-dir -r base-requirements.txt
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
 && rm -rf /var/lib/apt/lists/*
RUN apt-get -y update; apt-get -y install curl
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN mkdir -p logs
EXPOSE 5000
CMD ["python", "run.py"]
