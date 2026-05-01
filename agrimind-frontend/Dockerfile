# Dockerfile for AgriMind Frontend
FROM node:18-alpine AS builder

WORKDIR /app

# Copy package.json and package-lock.json
COPY package*.json ./

# Install dependencies
RUN npm ci

# Copy source code
COPY . .

# Build the application
RUN npm run build

# Production stage
FROM node:18-alpine

WORKDIR /app

# Install serve to run the React app
RUN npm install -g serve

# Copy built application from builder
COPY --from=builder /app/build ./build

# Expose port
EXPOSE 3000

# Environment variable for API URL
ENV REACT_APP_API_URL=http://localhost:8000

# Start the application
CMD ["serve", "-s", "build", "-l", "3000"]
