# SummarizeAI Frontend

A modern Next.js frontend application for the Text Summarization API. Built with React, TypeScript, and Tailwind CSS, featuring a premium dark theme with glassmorphism design.

![Next.js](https://img.shields.io/badge/Next.js-16-black)
![TypeScript](https://img.shields.io/badge/TypeScript-5.0-blue)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-4.0-cyan)

## Features

- **Modern UI/UX**: Glassmorphism design with animated backgrounds and gradient accents
- **Real-time Status**: Live API health monitoring with status indicators
- **Single Summarization**: Summarize individual texts with customizable beam width
- **Batch Mode**: Process up to 10 texts simultaneously
- **Statistics Display**: View compression ratio, processing time, and character counts
- **Copy to Clipboard**: One-click copying of generated summaries
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Dark Theme**: Premium dark mode with accent colors

## Getting Started

### Prerequisites

- Node.js >= 18.0.0
- npm or yarn
- Running Express.js backend (on port 3000)

### Installation

```bash
cd frontend
npm install
```

### Configuration

Copy the environment example and configure:

```bash
cp .env.example .env.local
```

Edit `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:3000
```

### Development

Run the development server:

```bash
npm run dev
```

Open http://localhost:3001 in your browser.

### Production Build

```bash
npm run build
npm start
```

## Project Structure

```
frontend/
├── src/
│   ├── app/                    # Next.js App Router
│   │   ├── page.tsx           # Home page with summarizer
│   │   ├── layout.tsx         # Root layout with theme
│   │   ├── globals.css        # Global styles and design system
│   │   ├── batch/
│   │   │   └── page.tsx       # Batch summarization page
│   │   └── about/
│   │       └── page.tsx       # About and model info page
│   ├── components/            # Reusable UI components
│   │   ├── Header.tsx         # Navigation header
│   │   ├── Summarizer.tsx     # Main summarizer component
│   │   ├── StatusBadge.tsx    # API status indicator
│   │   ├── CopyButton.tsx     # Copy to clipboard button
│   │   ├── StatCard.tsx       # Statistics display
│   │   └── index.ts           # Component exports
│   └── lib/
│       └── api.ts             # API service and types
├── public/                    # Static assets
├── .env.example               # Environment template
├── .env.local                 # Local environment (git ignored)
├── next.config.ts             # Next.js configuration
├── tailwind.config.ts         # Tailwind configuration
└── package.json
```

## Design System

The frontend uses a custom design system with carefully selected colors and components.

### Colors
| Color | Value | Usage |
|-------|-------|-------|
| Primary Start | #667eea | Gradient start, accents |
| Primary End | #764ba2 | Gradient end |
| Accent Cyan | #00d4ff | Highlights, stats |
| Accent Pink | #ff6b9d | Secondary accents |
| Background | #0f0f1a | Main background |

### Components
- **Glass Cards**: Frosted glass effect with backdrop blur
- **Gradient Buttons**: Animated hover effects with shimmer
- **Status Badges**: Color-coded with pulsing indicators
- **Stat Cards**: Animated statistics display

## API Integration

The frontend connects to the Express.js backend with these endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Check API health status |
| `/summarize` | POST | Summarize single text |
| `/summarize/batch` | POST | Summarize multiple texts |
| `/model/info` | GET | Get model information |

### Usage Example

```typescript
import { apiService } from '@/lib/api';

// Single summarization
const result = await apiService.summarize(text, beamWidth);
console.log(result.summary);

// Batch summarization
const batchResult = await apiService.batchSummarize(texts, beamWidth);
console.log(batchResult.results);
```

## Available Scripts

| Command | Description |
|---------|-------------|
| `npm run dev` | Start development server on port 3001 |
| `npm run build` | Build for production |
| `npm start` | Start production server on port 3001 |
| `npm run lint` | Run ESLint |

## Pages

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Main summarizer interface |
| Batch Mode | `/batch` | Multi-text summarization |
| About | `/about` | Model architecture and tech stack |

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Responsive Breakpoints

| Device | Width |
|--------|-------|
| Desktop | 1024px+ |
| Tablet | 768px - 1023px |
| Mobile | < 768px |

## Security

- No sensitive data stored in browser
- CORS configured on backend
- Environment variables for API URL configuration
- Input validation on all forms

## License

ISC

---

Built for the Text Summarization AI Project
