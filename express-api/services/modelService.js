/**
 * Model Service - Handles communication with Python inference backend
 * Uses python-shell to run Python scripts for summarization
 */

const { PythonShell } = require('python-shell');
const path = require('path');
const fs = require('fs');

// Configuration
const PROJECT_ROOT = path.resolve(__dirname, '..', '..');
const MODEL_DIR = path.join(PROJECT_ROOT, 'models', 'saved');
const PYTHON_SCRIPT = path.join(__dirname, '..', 'python', 'inference_bridge.py');

class ModelService {
    constructor() {
        this._isLoaded = false;
        this._tokenizersExist = false;
    }

    /**
     * Initialize the model service - check for tokenizers
     */
    async initialize() {
        console.log('📦 Initializing Model Service...');

        try {
            // Check if tokenizer files exist
            const textTokenizerPath = path.join(MODEL_DIR, 'text_tokenizer.pkl');
            const summaryTokenizerPath = path.join(MODEL_DIR, 'summary_tokenizer.pkl');

            if (!fs.existsSync(textTokenizerPath)) {
                console.warn(`⚠️  Text tokenizer not found at ${textTokenizerPath}`);
                console.warn('⚠️  Server starting without tokenizers - /summarize will return 503');
                return;
            }

            if (!fs.existsSync(summaryTokenizerPath)) {
                console.warn(`⚠️  Summary tokenizer not found at ${summaryTokenizerPath}`);
                console.warn('⚠️  Server starting without tokenizers - /summarize will return 503');
                return;
            }

            // Check if encoder and decoder models exist
            const encoderPath = path.join(MODEL_DIR, 'encoder.keras');
            const decoderPath = path.join(MODEL_DIR, 'decoder.keras');

            if (!fs.existsSync(encoderPath) || !fs.existsSync(decoderPath)) {
                console.warn('⚠️  Encoder or decoder model not found');
                console.warn('⚠️  Server starting but summarization may fail');
            }

            this._tokenizersExist = true;
            this._isLoaded = true;
            console.log('✅ Model Service initialized - tokenizers found');

        } catch (error) {
            console.error('❌ Failed to initialize Model Service:', error);
            this._isLoaded = false;
        }
    }

    /**
     * Check if models are loaded and ready
     */
    isLoaded() {
        return this._isLoaded && this._tokenizersExist;
    }

    /**
     * Generate summary using Python inference
     */
    async summarize(text, beamWidth = 4) {
        if (!this.isLoaded()) {
            throw new Error('Models not loaded');
        }

        return new Promise((resolve, reject) => {
            const options = {
                mode: 'text',  // Use text mode for more control
                pythonPath: process.env.PYTHON_PATH || 'python',
                pythonOptions: ['-u'], // unbuffered output
                scriptPath: path.join(__dirname, '..', 'python'),
                args: [text, beamWidth.toString()]
            };

            // Add project root to PYTHONPATH
            options.env = {
                ...process.env,
                PYTHONPATH: PROJECT_ROOT,
                TF_CPP_MIN_LOG_LEVEL: '3',  // Suppress TensorFlow logs
                PYTHONWARNINGS: 'ignore'
            };

            PythonShell.run('inference_bridge.py', options)
                .then((results) => {
                    if (results && results.length > 0) {
                        // Find the last line that looks like JSON
                        let jsonResult = null;
                        for (let i = results.length - 1; i >= 0; i--) {
                            const line = results[i].trim();
                            if (line.startsWith('{') && line.endsWith('}')) {
                                try {
                                    jsonResult = JSON.parse(line);
                                    break;
                                } catch (e) {
                                    // Try next line
                                }
                            }
                        }

                        if (jsonResult) {
                            if (jsonResult.error) {
                                reject(new Error(jsonResult.error));
                            } else {
                                resolve(jsonResult.summary);
                            }
                        } else {
                            console.error('Python output:', results);
                            reject(new Error('Invalid response from Python inference'));
                        }
                    } else {
                        reject(new Error('No response from Python inference'));
                    }
                })
                .catch((error) => {
                    console.error('Python inference error:', error);
                    reject(new Error(`Inference failed: ${error.message}`));
                });
        });
    }

    /**
     * Test Python connection
     */
    async testPythonConnection() {
        return new Promise((resolve, reject) => {
            const options = {
                mode: 'json',
                pythonPath: process.env.PYTHON_PATH || 'python',
                scriptPath: path.join(__dirname, '..', 'python'),
                args: ['--test']
            };

            options.env = {
                ...process.env,
                PYTHONPATH: PROJECT_ROOT
            };

            PythonShell.run('inference_bridge.py', options)
                .then((results) => {
                    if (results && results.length > 0 && results[0].status === 'ok') {
                        resolve(true);
                    } else {
                        reject(new Error('Python connection test failed'));
                    }
                })
                .catch((error) => {
                    reject(error);
                });
        });
    }

    /**
     * Get model information
     */
    async getModelInfo() {
        const encoderPath = path.join(MODEL_DIR, 'encoder.keras');
        const decoderPath = path.join(MODEL_DIR, 'decoder.keras');

        return {
            encoder_path: encoderPath,
            decoder_path: decoderPath,
            max_text_length: parseInt(process.env.MAX_TEXT_LEN || '400'),
            max_summary_length: parseInt(process.env.MAX_SUMMARY_LEN || '60'),
            latent_dimension: parseInt(process.env.LATENT_DIM || '512'),
            model_dir: MODEL_DIR,
            tokenizers_loaded: this._tokenizersExist
        };
    }

    /**
     * Cleanup resources
     */
    cleanup() {
        console.log('🧹 Cleaning up Model Service...');
        this._isLoaded = false;
        this._tokenizersExist = false;
    }
}

// Export singleton instance
module.exports = new ModelService();
