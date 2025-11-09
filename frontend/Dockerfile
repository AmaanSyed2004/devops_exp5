FROM node:18-alpine
WORKDIR /app

# install production deps only
COPY package.json package-lock.json* ./
RUN npm install --production || true

COPY . .
ENV PORT=3000
EXPOSE 3000
CMD ["node", "app.js"]
