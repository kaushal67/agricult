# AgriMind Frontend

A modern React web interface for the AgriMind AI-powered agriculture system.

## Features

- 🚜 **Farm Analysis**: Comprehensive farm analysis with weather, soil, and crop health insights
- 💬 **Q&A Interface**: Ask agricultural questions and get AI-powered answers
- 📊 **Real-time Results**: Get instant recommendations based on your farm data
- 📱 **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- 🎨 **Modern UI**: Clean, intuitive interface with real-time updates

## Prerequisites

- Node.js 14.0 or higher
- npm or yarn
- Backend server running on `http://localhost:8000`

## Installation

1. Navigate to the frontend directory:

```bash
cd agrimind-frontend
```

2. Install dependencies:

```bash
npm install
```

3. Create a `.env` file with:

```
REACT_APP_API_URL=http://localhost:8000
```

## Running the Application

### Development Mode

```bash
npm start
```

The application will open at `http://localhost:3000`

### Production Build

```bash
npm run build
```

This creates an optimized production build in the `build` folder.

### Testing

```bash
npm test
```

## Project Structure

```
src/
├── components/          # Reusable React components
│   ├── Header.jsx
│   ├── AnalysisForm.jsx
│   ├── ChatBox.jsx
│   └── ResultsDisplay.jsx
├── pages/              # Page components
│   ├── HomePage.jsx
│   ├── AnalysisPage.jsx
│   └── ChatPage.jsx
├── services/           # API services
│   └── api.js
├── styles/             # CSS stylesheets
│   ├── Header.css
│   ├── components.css
│   ├── pages.css
│   └── index.css
├── App.jsx             # Main application component
├── App.css             # Global styles
└── index.js            # React entry point
```

## Available Pages

### Home (`/`)
- Welcome page with system overview
- Quick links to analysis and Q&A
- System status indicator
- Feature highlights

### Analysis (`/analysis`)
- Comprehensive farm analysis form
- Fields for weather, soil, and crop data
- Real-time analysis results
- Actionable recommendations

### Q&A (`/chat`)
- Chat interface for agricultural queries
- Real-time responses from AI assistant
- Message history
- Typing indicators

## API Integration

The frontend communicates with the backend via REST API:

### Key Endpoints

- `POST /analyze` - Full farm analysis
- `POST /soil-analysis` - Soil-specific analysis
- `POST /weather-analysis` - Weather analysis
- `POST /crop-health` - Crop health diagnosis
- `POST /chat` - Q&A queries
- `GET /search-knowledge` - Knowledge base search

See the backend documentation for detailed API specs.

## Styling

The application uses CSS Grid and Flexbox for responsive layouts:

- **Color Scheme**: Green primary color, blue secondary
- **Breakpoints**: 768px for tablet, 1200px for desktop
- **Animations**: Smooth transitions and interactive states

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### Backend Connection Error

If you see "Network error. Make sure the backend is running.":

1. Check if the backend server is running on `http://localhost:8000`
2. Verify the `REACT_APP_API_URL` in `.env` file
3. Check browser console for CORS errors

### Form Not Submitting

- Ensure all required fields are filled
- Check backend logs for API errors
- Verify network tab in developer tools

## Performance

- Lazy loading for optimized bundle size
- Memoization for component optimization
- Efficient state management with React hooks
- Responsive images and assets

## Deployment

### To Vercel

```bash
vercel
```

### To Netlify

```bash
npm run build
netlify deploy --prod --dir=build
```

### Docker Deployment

```bash
docker build -t agrimind-frontend .
docker run -p 3000:3000 agrimind-frontend
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Create a Pull Request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, contact the AgriMind team or open an issue on GitHub.
