
# How to run (in PowerShell):
#   docker build -t backend .
#   docker run -it -p 9122:9122 -v ${PWD}/data:/data backend
#
# For debugging:
#   docker ps
#   docker exec -it [id] /bin/bash

FROM node:24.8.0

WORKDIR /usr/src/app
COPY ./package*.json ./
RUN npm install
COPY ./ ./
RUN rm -rf ./dist
RUN npx tsc

EXPOSE 9122
ENTRYPOINT [ "node", "./dist/src/server/server.js" ]
