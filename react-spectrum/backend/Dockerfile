
# How to run (in PowerShell):
#   docker build -t backend .
#   docker run -it -p 9122:9122 -v ${PWD}/data:/data backend
#
# For debugging:
#   docker ps
#   docker exec -it [id] /bin/bash

FROM python:3.12-slim

WORKDIR /usr/src/app

RUN apt-get update && apt-get install -y --no-install-recommends build-essential

COPY ./requirements.txt ./
RUN pip install -r requirements.txt
COPY ./main.py ./

EXPOSE 9122
ENTRYPOINT ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "9122"]
