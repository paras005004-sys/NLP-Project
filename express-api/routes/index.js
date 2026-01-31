// Export all routes
const summarizeRouter = require('./summarize');
const healthRouter = require('./health');
const modelRouter = require('./model');

module.exports = {
    summarizeRouter,
    healthRouter,
    modelRouter
};
