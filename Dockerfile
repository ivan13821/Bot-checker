FROM python:3.11-slim

RUN apt-get clean && apt-get update
RUN pip install --upgrade pip

RUN apt-get install -y python3 python3-pip python3-venv

RUN apt update

RUN apt-get update
RUN apt-get install -y python3-dev libpq-dev

WORKDIR /app

RUN mkdir -p logs
RUN chmod 777 logs

RUN apt update

COPY requirements.txt .
RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt


COPY . .

RUN chmod +x main.py

CMD python3 main.py