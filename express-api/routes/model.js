const express = require('express');
const router = express.Router();
const modelService = require('../services/modelService');
const path = require('path');

/**
 * GET /model/info
 * Get information about the loaded model
 */
router.get('/info', async (req, res, next) => {
    try {
        if (!modelService.isLoaded()) {
            return res.status(503).json({
                error: 'Service Unavailable',
                detail: 'Tokenizers not loaded'
            });
        }

        const modelInfo = await modelService.getModelInfo();
        res.json(modelInfo);

    } catch (error) {
        console.error('Model info error:', error);
        next(error);
    }
});

/**
 * POST /model/reload
 * Reload the model and tokenizers
 */
router.post('/reload', async (req, res, next) => {
    try {
        console.log('Reloading models...');

        await modelService.cleanup();
        await modelService.initialize();

        res.json({
            message: 'Models reloaded successfully',
            status: modelService.isLoaded() ? 'loaded' : 'failed',
            timestamp: new Date().toISOString()
        });

    } catch (error) {
        console.error('Model reload error:', error);
        next(error);
    }
});

/**
 * GET /model/status
 * Get current model loading status
 */
router.get('/status', (req, res) => {
    res.json({
        loaded: modelService.isLoaded(),
        timestamp: new Date().toISOString()
    });
});

module.exports = router;
