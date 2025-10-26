# How to run:
#   docker build -t frontend .
#   docker run -it -p 9123:9123 frontend
#
# For debugging:
#   run
#   docker ps
#   docker exec -it [id] /bin/sh

FROM node:24.8.0 AS build

WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:stable-alpine3.21 AS production
COPY ./nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 9123
CMD ["nginx", "-g", "daemon off;"]