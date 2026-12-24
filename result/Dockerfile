FROM node:18-slim

WORKDIR /usr/local/app

RUN apt-get update && \
    apt-get install -y --no-install-recommends curl tini && \
    rm -rf /var/lib/apt/lists/*

RUN npm install -g nodemon

COPY package*.json ./

RUN npm ci --omit=dev && \
    npm cache clean --force && \
    mv node_modules /node_modules

COPY server.js .
COPY votes.js .
COPY views/ ./views/

ENV PORT=80

EXPOSE 80

ENTRYPOINT ["/usr/bin/tini", "--"]

CMD ["node", "server.js"]
