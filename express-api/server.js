// ============================================
// Express.js Backend for Text Summarization
// ============================================

const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const compression = require('compression');
const morgan = require('morgan');
const path = require('path');
require('dotenv').config({ path: path.join(__dirname, '..', '.env') });

const app = express();
const PORT = process.env.EXPRESS_PORT || 3000;

// Import routes
const { summarizeRouter, healthRouter, modelRouter } = require('./routes');

// Import model service
const modelService = require('./services/modelService');

// ============================================
// Middleware
// ============================================

// Security headers
app.use(helmet());

// CORS configuration
app.use(cors({
    origin: process.env.CORS_ORIGIN || '*',
    credentials: true,
    methods: ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
    allowedHeaders: ['Content-Type', 'Authorization']
}));

// Compression
app.use(compression());

// Request logging
app.use(morgan('combined'));

// Body parsing
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: true, limit: '10mb' }));

// Request timing middleware
app.use((req, res, next) => {
    req.startTime = Date.now();
    next();
});

// ============================================
// Routes
// ============================================

// Root endpoint
app.get('/', (req, res) => {
    res.json({
        message: 'Text Summarization API (Express.js)',
        docs: '/api-docs',
        health: '/health',
        version: '1.0.0'
    });
});

// API routes
app.use('/health', healthRouter);
app.use('/summarize', summarizeRouter);
app.use('/model', modelRouter);

// ============================================
// Error Handling
// ============================================

// 404 handler
app.use((req, res) => {
    res.status(404).json({
        error: 'Not Found',
        message: `Route ${req.method} ${req.path} not found`
    });
});

// Global error handler
app.use((err, req, res, next) => {
    console.error('Error:', err);
    
    const statusCode = err.statusCode || 500;
    const message = err.message || 'Internal Server Error';
    
    res.status(statusCode).json({
        error: statusCode === 500 ? 'Internal Server Error' : message,
        detail: process.env.NODE_ENV === 'development' ? err.stack : undefined
    });
});

// ============================================
// Server Startup
// ============================================

async function startServer() {
    try {
        console.log('🚀 Starting Express.js Text Summarization API...');
        
        // Initialize model service (load tokenizers)
        await modelService.initialize();
        
        // Start server
        app.listen(PORT, '0.0.0.0', () => {
            console.log(`✅ Server running on http://localhost:${PORT}`);
            console.log(`📚 API Docs: http://localhost:${PORT}/api-docs`);
            console.log(`❤️  Health Check: http://localhost:${PORT}/health`);
        });
        
    } catch (error) {
        console.error('❌ Failed to start server:', error);
        process.exit(1);
    }
}

// Handle graceful shutdown
process.on('SIGTERM', () => {
    console.log('SIGTERM received, shutting down gracefully...');
    modelService.cleanup();
    process.exit(0);
});

process.on('SIGINT', () => {
    console.log('SIGINT received, shutting down gracefully...');
    modelService.cleanup();
    process.exit(0);
});

// Start the server
startServer();

module.exports = app;
