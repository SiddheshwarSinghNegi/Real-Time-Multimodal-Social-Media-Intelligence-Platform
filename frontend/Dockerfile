FROM node:20-alpine
WORKDIR /app
COPY package.json angular.json tsconfig.json ./
COPY src ./src
RUN npm i
EXPOSE 4200
CMD ["npx","@angular/cli@17","serve","--host","0.0.0.0","--port","4200"]
