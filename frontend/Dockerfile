FROM node:20-alpine3.19

# Set security environment variables
ENV NODE_ENV=development
ENV NPM_CONFIG_LOGLEVEL=warn

WORKDIR /app

# Create non-root user first
RUN addgroup -g 1001 -S nodejs && adduser -S vuejs -u 1001

# Copy package files and install dependencies as root first
COPY package*.json ./
RUN npm install

# Change ownership to vuejs user
RUN chown -R vuejs:nodejs /app

# Switch to non-root user
USER vuejs

# Copy source code
COPY . .

EXPOSE 3000

CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]