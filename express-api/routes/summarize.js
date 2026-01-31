const express = require('express');
const router = express.Router();
const modelService = require('../services/modelService');
const { validateSummarizeRequest, validateBatchRequest } = require('../middleware/validators');

/**
 * POST /summarize
 * Generate a summary for the provided text
 */
router.post('/', validateSummarizeRequest, async (req, res, next) => {
    try {
        // Check if models are loaded
        if (!modelService.isLoaded()) {
            return res.status(503).json({
                error: 'Service Unavailable',
                detail: 'Models are not loaded. Please try again later.'
            });
        }

        const { text, beam_width = 4, max_length = null } = req.body;
        const startTime = Date.now();

        // Generate summary using Python inference
        const summary = await modelService.summarize(text, beam_width);

        const processingTime = Date.now() - startTime;
        const originalLength = text.length;
        const summaryLength = summary.length;
        const compressionRatio = originalLength > 0
            ? parseFloat((summaryLength / originalLength).toFixed(4))
            : 0;

        res.json({
            summary,
            original_length: originalLength,
            summary_length: summaryLength,
            compression_ratio: compressionRatio,
            processing_time_ms: processingTime
        });

    } catch (error) {
        console.error('Summarization error:', error);

        if (error.message.includes('validation')) {
            return res.status(400).json({
                error: 'Bad Request',
                detail: error.message
            });
        }

        next(error);
    }
});

/**
 * POST /summarize/batch
 * Summarize multiple texts in a single request
 */
router.post('/batch', validateBatchRequest, async (req, res, next) => {
    try {
        if (!modelService.isLoaded()) {
            return res.status(503).json({
                error: 'Service Unavailable',
                detail: 'Models not loaded'
            });
        }

        const { texts, beam_width = 4 } = req.body;

        if (texts.length > 10) {
            return res.status(400).json({
                error: 'Bad Request',
                detail: 'Maximum 10 texts per batch'
            });
        }

        if (texts.length === 0) {
            return res.status(400).json({
                error: 'Bad Request',
                detail: 'At least one text required'
            });
        }

        const totalStart = Date.now();
        const results = [];

        for (const text of texts) {
            try {
                const start = Date.now();
                const summary = await modelService.summarize(text, beam_width);
                const elapsed = Date.now() - start;

                results.push({
                    summary,
                    original_length: text.length,
                    summary_length: summary.length,
                    processing_time_ms: elapsed,
                    error: null
                });
            } catch (error) {
                results.push({
                    summary: null,
                    error: error.message
                });
            }
        }

        const totalElapsed = Date.now() - totalStart;

        res.json({
            results,
            total_processing_time_ms: totalElapsed,
            count: texts.length
        });

    } catch (error) {
        console.error('Batch summarization error:', error);
        next(error);
    }
});

module.exports = router;
