# AgriMind Frontend Setup Guide

Complete setup and deployment guide for the AgriMind React frontend.

## Table of Contents

1. [Quick Start](#quick-start)
2. [Detailed Installation](#detailed-installation)
3. [Running the Application](#running-the-application)
4. [Configuration](#configuration)
5. [Building for Production](#building-for-production)
6. [Docker Deployment](#docker-deployment)
7. [Troubleshooting](#troubleshooting)
8. [Development Best Practices](#development-best-practices)

## Quick Start

```bash
# 1. Navigate to frontend directory
cd agrimind-frontend

# 2. Install dependencies
npm install

# 3. Start development server
npm start

# 4. Open browser at http://localhost:3000
```

## Detailed Installation

### Prerequisites

Ensure you have the following installed:

```bash
# Check Node.js version (14.0 or higher required)
node --version

# Check npm version
npm --version
```

If not installed, download from [nodejs.org](https://nodejs.org)

### Step-by-Step Installation

1. **Navigate to Frontend Directory**

```bash
cd agrimind-frontend
```

2. **Install Dependencies**

```bash
npm install
```

This installs all required packages listed in `package.json`:
- React 18.2.0
- React Router 6.20.0
- Axios 1.6.0
- React Icons 4.12.0
- React Loader Spinner 5.4.0

3. **Verify Installation**

```bash
npm --version    # Should show 8.0 or higher
ls node_modules  # Should contain many packages
```

## Running the Application

### Development Mode

Start the development server with hot reload:

```bash
npm start
```

The app will automatically open at `http://localhost:3000`

**Features in development:**
- Hot reload when you save files
- Error overlay for debugging
- React DevTools support
- Network requests visible in console

### Production Mode

Build and serve production version:

```bash
# Build optimized production bundle
npm run build

# Serve production build locally
npx serve -s build -l 3000
```

## Configuration

### Environment Variables

Create `.env` file in the frontend directory:

```bash
# .env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_ENV=development
```

**Important Note:** Environment variables must start with `REACT_APP_` to be accessible in React.

### API Configuration

The API base URL is configured in `src/services/api.js`:

```javascript
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
```

To change the backend URL:

1. Edit `.env` file:
   ```
   REACT_APP_API_URL=http://your-backend-url:8000
   ```

2. Restart the development server:
   ```bash
   npm start
   ```

### CORS Configuration

The backend already has CORS enabled. If you get CORS errors:

1. Check backend is running
2. Verify `REACT_APP_API_URL` is correct
3. Check browser console for specific errors

## Building for Production

### Create Optimized Build

```bash
npm run build
```

This creates a `build` folder with:
- Minified JavaScript
- Optimized CSS
- Compressed assets
- ~200KB bundle size (gzipped)

### Verify Production Build

```bash
npx serve -s build -l 3000
open http://localhost:3000
```

### Analyze Bundle Size

```bash
npm install -g source-map-explorer
source-map-explorer 'build/static/js/*.js'
```

## Docker Deployment

### Build Docker Image

```bash
docker build -t agrimind-frontend:latest .
```

### Run Docker Container

```bash
docker run -p 3000:3000 \
  -e REACT_APP_API_URL=http://localhost:8000 \
  agrimind-frontend:latest
```

Access at `http://localhost:3000`

### Docker Compose (Full Stack)

Run both backend and frontend:

```bash
docker-compose up
```

This starts:
- Backend on port 8000
- Frontend on port 3000
- Nginx reverse proxy on port 80

## Deployment Options

### Option 1: Vercel (Recommended)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel

# Production deployment
vercel --prod
```

**Environment Variables:**
- Set `REACT_APP_API_URL` in Vercel dashboard

### Option 2: Netlify

```bash
# Install Netlify CLI
npm i -g netlify-cli

# Build and deploy
npm run build
netlify deploy --prod --dir=build
```

### Option 3: Traditional Server

```bash
# Build production bundle
npm run build

# Copy build folder to web server
scp -r build/ user@your-server:/var/www/agrimind

# Configure web server (nginx/apache) to serve build folder
```

### Option 4: AWS S3 + CloudFront

```bash
# Build production bundle
npm run build

# Deploy to S3
aws s3 sync build/ s3://your-bucket/ --delete

# Invalidate CloudFront cache
aws cloudfront create-invalidation --distribution-id YOUR_ID --paths "/*"
```

## Troubleshooting

### Port Already in Use

If port 3000 is already in use:

```bash
# On Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# On Mac/Linux
lsof -ti:3000 | xargs kill -9

# Or use different port
PORT=3001 npm start
```

### Module Not Found Error

```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
npm start
```

### Blank Page on Load

1. Check browser console for errors (F12)
2. Verify backend is running on correct URL
3. Check network tab for API call failures
4. Clear browser cache: Ctrl+Shift+Delete

### Backend Connection Errors

```
Error: Network error. Make sure the backend is running.
```

**Solution:**

1. Check backend is running:
   ```bash
   curl http://localhost:8000/health
   ```

2. Verify `REACT_APP_API_URL` in `.env`

3. Check CORS settings in backend

4. Check firewall/network connectivity

### Slow Performance

1. **Check bundle size:**
   ```bash
   npm run build
   ls -lh build/static/js/
   ```

2. **Analyze performance:**
   - Open DevTools → Lighthouse tab
   - Run performance audit

3. **Optimize:**
   - Enable gzip compression
   - Use CDN for static assets
   - Implement code splitting

## Development Best Practices

### Folder Structure

```
src/
├── components/     # Reusable components
├── pages/         # Page components
├── services/      # API and business logic
├── styles/        # Global and component styles
├── App.jsx        # Main component
└── index.js       # Entry point
```

### Component Guidelines

1. **Keep components small**: Each component should do one thing
2. **Use functional components**: No class components needed
3. **Props validation**: Use prop types or TypeScript
4. **State management**: Use React hooks (useState, useContext)

### Performance Tips

1. **Memoization**: Use `React.memo()` for expensive components
2. **Lazy loading**: Use `React.lazy()` for route splitting
3. **Event debouncing**: Debounce search and filter inputs
4. **Image optimization**: Use modern formats (WebP)

### Testing

```bash
# Run tests
npm test

# Watch mode
npm test -- --watch

# Coverage report
npm test -- --coverage
```

### Code Quality

```bash
# Format code (add ESLint in future)
npm run format

# Lint code
npm run lint
```

## Common Tasks

### Add New Page

1. Create `src/pages/NewPage.jsx`
2. Add route in `App.jsx`:
   ```jsx
   <Route path="/new" element={<NewPage />} />
   ```
3. Add navigation link in `Header.jsx`

### Add New Component

1. Create `src/components/NewComponent.jsx`
2. Add styles in `src/styles/components.css`
3. Import and use in pages

### Make API Call

```javascript
import agriMindAPI from '../services/api';

// In your component
const data = await agriMindAPI.chat({ query: 'user input' });
```

## Security Considerations

1. **Never hardcode secrets**: Use environment variables
2. **Validate user input**: Sanitize before sending to API
3. **HTTPS in production**: Always use HTTPS
4. **Rate limiting**: Implement on backend
5. **CORS**: Configure properly in backend

## Monitoring

### Error Tracking

```javascript
// Add Sentry for error tracking
import * as Sentry from "@sentry/react";

Sentry.init({
  dsn: "YOUR_SENTRY_DSN",
  environment: process.env.REACT_APP_ENV,
});
```

### Analytics

```javascript
// Add Google Analytics
import ReactGA from 'react-ga4';

ReactGA.initialize('YOUR_GA_ID');
```

## Support

For issues:
1. Check this guide's troubleshooting section
2. Review browser console errors
3. Check backend logs
4. Open issue on GitHub
5. Contact support team

## Next Steps

1. Customize styling to match your brand
2. Add user authentication
3. Implement data persistence (localStorage)
4. Add offline support with Service Workers
5. Set up CI/CD pipeline
6. Configure monitoring and analytics
