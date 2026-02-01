'use client';

import { useState, useCallback } from 'react';
import { apiService, SummarizeResponse } from '@/lib/api';
import { CopyButton } from './CopyButton';
import { StatsGrid } from './StatCard';

const MAX_CHARS = 10000;
const MIN_CHARS = 50;

const SAMPLE_TEXTS = [
    `Scientists at MIT have made a groundbreaking discovery in quantum computing, successfully demonstrating a new type of error correction that could make quantum computers far more reliable. The breakthrough involves using a novel approach to protect quantum information from the noise and interference that typically causes errors in quantum systems. Researchers say this could accelerate the development of practical quantum computers by several years, potentially revolutionizing fields from drug discovery to cryptography. The team's paper, published in Nature, describes how their method can correct errors without requiring as many additional qubits as previous approaches, making quantum computers more feasible to build and operate.`,
    `The global renewable energy market experienced unprecedented growth in 2024, with solar and wind power installations reaching record levels across all continents. According to the International Energy Agency's latest report, clean energy now accounts for over 35% of global electricity generation, a significant increase from 28% just two years ago. Investment in renewable technology exceeded $500 billion, driven by falling costs and supportive government policies. Experts predict that by 2030, renewable sources could provide more than half of the world's electricity needs.`,
    `A new archaeological discovery in Egypt has unveiled what researchers believe to be a previously unknown pharaoh's tomb dating back to approximately 2500 BCE. The elaborate underground complex, located near the Valley of the Kings, contains remarkably well-preserved artifacts, hieroglyphics, and mummified remains. Archaeologists have found numerous gold objects, ceramic vessels, and papyrus scrolls that could provide new insights into Ancient Egyptian civilization during the Old Kingdom period.`
];

export function Summarizer() {
    const [inputText, setInputText] = useState('');
    const [result, setResult] = useState<SummarizeResponse | null>(null);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [beamWidth, setBeamWidth] = useState(4);

    const charCount = inputText.length;
    const isValidLength = charCount >= MIN_CHARS && charCount <= MAX_CHARS;

    const handleSummarize = useCallback(async () => {
        if (!inputText.trim() || !isValidLength) return;

        setIsLoading(true);
        setError(null);
        setResult(null);

        try {
            const response = await apiService.summarize(inputText, beamWidth);
            setResult(response);
        } catch (err) {
            setError(err instanceof Error ? err.message : 'Failed to summarize text');
        } finally {
            setIsLoading(false);
        }
    }, [inputText, beamWidth, isValidLength]);

    const handleClear = useCallback(() => {
        setInputText('');
        setResult(null);
        setError(null);
    }, []);

    const loadSampleText = useCallback(() => {
        const randomIndex = Math.floor(Math.random() * SAMPLE_TEXTS.length);
        setInputText(SAMPLE_TEXTS[randomIndex]);
        setResult(null);
        setError(null);
    }, []);

    const getCharCountClass = () => {
        if (charCount > MAX_CHARS) return 'error';
        if (charCount > MAX_CHARS * 0.9) return 'warning';
        return '';
    };

    return (
        <div className="main-grid">
            {/* Input Section */}
            <div className="glass-card p-8">
                <div className="flex items-center justify-between mb-6">
                    <h2 className="text-xl font-semibold flex items-center gap-2">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" className="text-[var(--primary-start)]">
                            <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7" />
                            <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z" />
                        </svg>
                        Input Text
                    </h2>
                    <button onClick={loadSampleText} className="btn-secondary text-sm">
                        Load Sample
                    </button>
                </div>

                <textarea
                    className="textarea-glass"
                    placeholder="Paste your article, news story, or any text you want to summarize... (minimum 50 characters)"
                    value={inputText}
                    onChange={(e) => setInputText(e.target.value)}
                    disabled={isLoading}
                />

                <div className={`char-counter ${getCharCountClass()}`}>
                    {charCount.toLocaleString()} / {MAX_CHARS.toLocaleString()} characters
                    {charCount < MIN_CHARS && charCount > 0 && (
                        <span className="ml-2">({MIN_CHARS - charCount} more needed)</span>
                    )}
                </div>

                {/* Beam Width Slider */}
                <div className="slider-container mt-6">
                    <div className="slider-label">
                        <span className="text-sm text-[var(--text-secondary)]">
                            Beam Width
                        </span>
                        <span className="text-sm font-semibold gradient-text">
                            {beamWidth}
                        </span>
                    </div>
                    <input
                        type="range"
                        min="1"
                        max="10"
                        value={beamWidth}
                        onChange={(e) => setBeamWidth(Number(e.target.value))}
                        className="slider-input"
                    />
                    <p className="text-xs text-[var(--text-muted)] mt-2">
                        Higher values produce better quality but take longer
                    </p>
                </div>

                {/* Action Buttons */}
                <div className="flex gap-4 mt-6">
                    <button
                        onClick={handleSummarize}
                        disabled={isLoading || !isValidLength || !inputText.trim()}
                        className="btn-primary flex-1 flex items-center justify-center gap-2"
                    >
                        {isLoading ? (
                            <>
                                <div className="spinner" />
                                Summarizing...
                            </>
                        ) : (
                            <>
                                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                                    <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" />
                                </svg>
                                Generate Summary
                            </>
                        )}
                    </button>
                    <button
                        onClick={handleClear}
                        disabled={isLoading}
                        className="btn-secondary"
                    >
                        Clear
                    </button>
                </div>
            </div>

            {/* Output Section */}
            <div className="glass-card p-8">
                <div className="flex items-center justify-between mb-6">
                    <h2 className="text-xl font-semibold flex items-center gap-2">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" className="text-[var(--accent-cyan)]">
                            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                            <polyline points="14 2 14 8 20 8" />
                            <line x1="16" y1="13" x2="8" y2="13" />
                            <line x1="16" y1="17" x2="8" y2="17" />
                            <polyline points="10 9 9 9 8 9" />
                        </svg>
                        Summary
                    </h2>
                    {result && <CopyButton text={result.summary} />}
                </div>

                {/* Error Display */}
                {error && (
                    <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-400 mb-6">
                        <div className="flex items-center gap-2">
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                                <circle cx="12" cy="12" r="10" />
                                <line x1="12" y1="8" x2="12" y2="12" />
                                <line x1="12" y1="16" x2="12.01" y2="16" />
                            </svg>
                            <span>{error}</span>
                        </div>
                    </div>
                )}

                {/* Result Display */}
                {result ? (
                    <>
                        <div className="min-h-[200px] p-5 rounded-xl bg-[rgba(0,0,0,0.3)] border border-[var(--border-glass)]">
                            <p className="text-[var(--text-primary)] leading-relaxed whitespace-pre-wrap">
                                {result.summary}
                            </p>
                        </div>

                        <StatsGrid
                            originalLength={result.original_length}
                            summaryLength={result.summary_length}
                            compressionRatio={result.compression_ratio}
                            processingTime={result.processing_time_ms}
                        />
                    </>
                ) : (
                    <div className="min-h-[200px] flex flex-col items-center justify-center text-center p-8">
                        <div className="w-16 h-16 mb-4 opacity-50 rounded-xl bg-gradient-to-br from-[#667eea] to-[#764ba2] flex items-center justify-center">
                            <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                                <rect x="3" y="3" width="18" height="18" rx="2" ry="2" />
                                <line x1="9" y1="9" x2="15" y2="15" />
                                <line x1="15" y1="9" x2="9" y2="15" />
                            </svg>
                        </div>
                        <p className="text-[var(--text-muted)]">
                            Your AI-generated summary will appear here
                        </p>
                        <p className="text-xs text-[var(--text-muted)] mt-2 opacity-60">
                            Paste some text and click &quot;Generate Summary&quot;
                        </p>
                    </div>
                )}
            </div>
        </div>
    );
}

export default Summarizer;
