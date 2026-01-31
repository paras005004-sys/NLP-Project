const express = require('express');
const router = express.Router();
const modelService = require('../services/modelService');

/**
 * GET /health
 * Check API and model health status
 */
router.get('/', (req, res) => {
    const isLoaded = modelService.isLoaded();

    res.json({
        status: isLoaded ? 'healthy' : 'unhealthy',
        models_loaded: isLoaded,
        version: '1.0.0',
        uptime: process.uptime(),
        memory: {
            used: Math.round(process.memoryUsage().heapUsed / 1024 / 1024),
            total: Math.round(process.memoryUsage().heapTotal / 1024 / 1024),
            unit: 'MB'
        },
        timestamp: new Date().toISOString()
    });
});

/**
 * GET /health/detailed
 * Detailed health check with all components
 */
router.get('/detailed', async (req, res) => {
    try {
        const health = {
            status: 'healthy',
            components: {
                server: { status: 'healthy', uptime: process.uptime() },
                python: { status: 'unknown' },
                tokenizers: { status: modelService.isLoaded() ? 'loaded' : 'not_loaded' }
            },
            system: {
                nodeVersion: process.version,
                platform: process.platform,
                arch: process.arch,
                pid: process.pid
            },
            timestamp: new Date().toISOString()
        };

        // Test Python connectivity
        try {
            await modelService.testPythonConnection();
            health.components.python.status = 'healthy';
        } catch (error) {
            health.components.python.status = 'unhealthy';
            health.components.python.error = error.message;
            health.status = 'degraded';
        }

        res.json(health);
    } catch (error) {
        res.status(500).json({
            status: 'unhealthy',
            error: error.message
        });
    }
});

module.exports = router;
