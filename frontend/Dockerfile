FROM node:20-alpine

RUN apk add --no-cache git

WORKDIR /frontend

RUN rm -rf node_modules

COPY package*.json ./

RUN npm install

COPY . .

RUN mkdir -p /frontend/node_modules \
    && chown -R node:node /frontend

EXPOSE 5173

CMD ["npm", "run", "dev"]
