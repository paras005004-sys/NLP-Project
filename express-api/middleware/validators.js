/**
 * Validation middleware for API requests
 */

/**
 * Validate summarize request body
 */
function validateSummarizeRequest(req, res, next) {
    const { text, beam_width, max_length } = req.body;

    // Validate text
    if (!text) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Text is required'
        });
    }

    if (typeof text !== 'string') {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Text must be a string'
        });
    }

    const trimmedText = text.trim();
    if (!trimmedText) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Text cannot be empty or whitespace only'
        });
    }

    if (trimmedText.length < 10) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Text must be at least 10 characters long'
        });
    }

    if (trimmedText.length > 10000) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Text cannot exceed 10000 characters'
        });
    }

    // Validate beam_width (optional)
    if (beam_width !== undefined) {
        const bw = parseInt(beam_width);
        if (isNaN(bw) || bw < 1 || bw > 10) {
            return res.status(400).json({
                error: 'Bad Request',
                detail: 'Beam width must be between 1 and 10'
            });
        }
        req.body.beam_width = bw;
    }

    // Validate max_length (optional)
    if (max_length !== undefined && max_length !== null) {
        const ml = parseInt(max_length);
        if (isNaN(ml) || ml < 10 || ml > 100) {
            return res.status(400).json({
                error: 'Bad Request',
                detail: 'Max length must be between 10 and 100'
            });
        }
        req.body.max_length = ml;
    }

    // Normalize text
    req.body.text = trimmedText;
    next();
}

/**
 * Validate batch summarize request
 */
function validateBatchRequest(req, res, next) {
    const { texts, beam_width } = req.body;

    // Validate texts array
    if (!texts) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Texts array is required'
        });
    }

    if (!Array.isArray(texts)) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Texts must be an array'
        });
    }

    if (texts.length === 0) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'At least one text is required'
        });
    }

    if (texts.length > 10) {
        return res.status(400).json({
            error: 'Bad Request',
            detail: 'Maximum 10 texts per batch'
        });
    }

    // Validate each text
    for (let i = 0; i < texts.length; i++) {
        if (typeof texts[i] !== 'string' || !texts[i].trim()) {
            return res.status(400).json({
                error: 'Bad Request',
                detail: `Text at index ${i} is invalid`
            });
        }
    }

    // Validate beam_width (optional)
    if (beam_width !== undefined) {
        const bw = parseInt(beam_width);
        if (isNaN(bw) || bw < 1 || bw > 10) {
            return res.status(400).json({
                error: 'Bad Request',
                detail: 'Beam width must be between 1 and 10'
            });
        }
        req.body.beam_width = bw;
    }

    next();
}

module.exports = {
    validateSummarizeRequest,
    validateBatchRequest
};
