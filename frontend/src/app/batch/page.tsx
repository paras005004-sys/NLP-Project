'use client';

import { useState, useCallback } from 'react';
import { Header } from '@/components';
import { CopyButton } from '@/components/CopyButton';
import { apiService, BatchResult } from '@/lib/api';

export default function BatchPage() {
    const [texts, setTexts] = useState<string[]>(['', '', '']);
    const [results, setResults] = useState<BatchResult[] | null>(null);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [beamWidth, setBeamWidth] = useState(4);
    const [totalTime, setTotalTime] = useState<number | null>(null);

    const addText = useCallback(() => {
        if (texts.length < 10) {
            setTexts([...texts, '']);
        }
    }, [texts]);

    const removeText = useCallback((index: number) => {
        if (texts.length > 1) {
            setTexts(texts.filter((_, i) => i !== index));
        }
    }, [texts]);

    const updateText = useCallback((index: number, value: string) => {
        const newTexts = [...texts];
        newTexts[index] = value;
        setTexts(newTexts);
    }, [texts]);

    const handleBatchSummarize = useCallback(async () => {
        const validTexts = texts.filter(t => t.trim().length >= 50);
        if (validTexts.length === 0) {
            setError('Please enter at least one text with 50+ characters');
            return;
        }

        setIsLoading(true);
        setError(null);
        setResults(null);

        try {
            const response = await apiService.batchSummarize(validTexts, beamWidth);
            setResults(response.results);
            setTotalTime(response.total_processing_time_ms);
        } catch (err) {
            setError(err instanceof Error ? err.message : 'Failed to process batch');
        } finally {
            setIsLoading(false);
        }
    }, [texts, beamWidth]);

    const handleClear = useCallback(() => {
        setTexts(['', '', '']);
        setResults(null);
        setError(null);
        setTotalTime(null);
    }, []);

    const validCount = texts.filter(t => t.trim().length >= 50).length;

    return (
        <main className="min-h-screen flex flex-col">
            <Header />

            {/* Page Header */}
            <section className="text-center px-8 pt-8 pb-12">
                <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-[var(--bg-glass)] border border-[var(--border-glass)] text-sm text-[var(--text-secondary)] mb-6">
                    <span className="w-2 h-2 rounded-full bg-gradient-to-r from-[#667eea] to-[#764ba2]" />
                    Process Multiple Texts
                </div>

                <h1 className="text-3xl md:text-4xl font-bold mb-4">
                    Batch <span className="gradient-text">Summarization</span>
                </h1>

                <p className="text-[var(--text-secondary)] max-w-xl mx-auto">
                    Summarize up to 10 texts at once. Ideal for processing multiple articles or documents efficiently.
                </p>
            </section>

            {/* Batch Input Section */}
            <section className="flex-1 px-8 pb-16">
                <div className="max-w-4xl mx-auto">
                    <div className="glass-card p-8">
                        {/* Settings Row */}
                        <div className="flex items-center justify-between mb-6 pb-6 border-b border-[var(--border-glass)]">
                            <div className="flex items-center gap-4">
                                <span className="text-sm text-[var(--text-secondary)]">
                                    {validCount} / {texts.length} texts ready
                                </span>
                                <span className="text-xs text-[var(--text-muted)]">
                                    (min 50 chars each)
                                </span>
                            </div>

                            <div className="flex items-center gap-4">
                                <label className="text-sm text-[var(--text-secondary)]">
                                    Beam Width:
                                    <span className="ml-2 font-semibold gradient-text">{beamWidth}</span>
                                </label>
                                <input
                                    type="range"
                                    min="1"
                                    max="10"
                                    value={beamWidth}
                                    onChange={(e) => setBeamWidth(Number(e.target.value))}
                                    className="slider-input w-24"
                                />
                            </div>
                        </div>

                        {/* Text Inputs */}
                        <div className="space-y-4 mb-6">
                            {texts.map((text, index) => (
                                <div key={index} className="relative group">
                                    <div className="flex items-start gap-3">
                                        <span className="w-8 h-8 flex items-center justify-center rounded-lg bg-[rgba(102,126,234,0.2)] text-sm font-semibold text-[var(--primary-start)] shrink-0 mt-3">
                                            {index + 1}
                                        </span>
                                        <div className="flex-1">
                                            <textarea
                                                className="textarea-glass !min-h-[100px]"
                                                placeholder={`Enter text ${index + 1} (minimum 50 characters)...`}
                                                value={text}
                                                onChange={(e) => updateText(index, e.target.value)}
                                                disabled={isLoading}
                                            />
                                            <div className="flex justify-between items-center mt-1">
                                                <span className={`text-xs ${text.length >= 50 ? 'text-green-400' : 'text-[var(--text-muted)]'}`}>
                                                    {text.length} characters
                                                    {text.length > 0 && text.length < 50 && ` (${50 - text.length} more needed)`}
                                                </span>
                                                {texts.length > 1 && (
                                                    <button
                                                        onClick={() => removeText(index)}
                                                        className="text-xs text-red-400 hover:text-red-300 transition-colors opacity-0 group-hover:opacity-100"
                                                        disabled={isLoading}
                                                    >
                                                        Remove
                                                    </button>
                                                )}
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            ))}
                        </div>

                        {/* Add More Button */}
                        {texts.length < 10 && (
                            <button
                                onClick={addText}
                                className="w-full py-3 border-2 border-dashed border-[var(--border-glass)] rounded-xl text-[var(--text-muted)] hover:border-[var(--primary-start)] hover:text-[var(--primary-start)] transition-all"
                                disabled={isLoading}
                            >
                                + Add Another Text ({10 - texts.length} slots remaining)
                            </button>
                        )}

                        {/* Error Display */}
                        {error && (
                            <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-400 mt-6">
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

                        {/* Action Buttons */}
                        <div className="flex gap-4 mt-8">
                            <button
                                onClick={handleBatchSummarize}
                                disabled={isLoading || validCount === 0}
                                className="btn-primary flex-1 flex items-center justify-center gap-2"
                            >
                                {isLoading ? (
                                    <>
                                        <div className="spinner" />
                                        Processing {validCount} texts...
                                    </>
                                ) : (
                                    <>
                                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                                            <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" />
                                        </svg>
                                        Summarize All ({validCount} texts)
                                    </>
                                )}
                            </button>
                            <button
                                onClick={handleClear}
                                disabled={isLoading}
                                className="btn-secondary"
                            >
                                Clear All
                            </button>
                        </div>
                    </div>

                    {/* Results Section */}
                    {results && (
                        <div className="glass-card p-8 mt-8">
                            <div className="flex items-center justify-between mb-6">
                                <h2 className="text-xl font-semibold flex items-center gap-2">
                                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" className="text-[var(--accent-cyan)]">
                                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                                        <polyline points="14 2 14 8 20 8" />
                                        <line x1="16" y1="13" x2="8" y2="13" />
                                        <line x1="16" y1="17" x2="8" y2="17" />
                                    </svg>
                                    Batch Results
                                </h2>
                                {totalTime && (
                                    <span className="text-sm text-[var(--text-muted)]">
                                        Total: {(totalTime / 1000).toFixed(2)}s
                                    </span>
                                )}
                            </div>

                            <div className="space-y-4">
                                {results.map((result, index) => (
                                    <div
                                        key={index}
                                        className={`p-4 rounded-xl ${result.error
                                                ? 'bg-red-500/10 border border-red-500/20'
                                                : 'bg-[rgba(0,0,0,0.3)] border border-[var(--border-glass)]'
                                            }`}
                                    >
                                        <div className="flex items-center justify-between mb-2">
                                            <span className="flex items-center gap-2">
                                                <span className="w-6 h-6 flex items-center justify-center rounded bg-[rgba(102,126,234,0.2)] text-xs font-semibold">
                                                    {index + 1}
                                                </span>
                                                {result.error ? (
                                                    <span className="text-red-400 text-sm">Error</span>
                                                ) : (
                                                    <span className="text-green-400 text-sm">Success</span>
                                                )}
                                            </span>
                                            {result.summary && <CopyButton text={result.summary} />}
                                        </div>

                                        {result.error ? (
                                            <p className="text-red-400 text-sm">{result.error}</p>
                                        ) : (
                                            <>
                                                <p className="text-[var(--text-primary)] leading-relaxed">
                                                    {result.summary}
                                                </p>
                                                <div className="flex gap-4 mt-3 text-xs text-[var(--text-muted)]">
                                                    <span>{result.original_length} to {result.summary_length} chars</span>
                                                    <span>|</span>
                                                    <span>{((result.processing_time_ms || 0) / 1000).toFixed(2)}s</span>
                                                </div>
                                            </>
                                        )}
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                </div>
            </section>

            {/* Footer */}
            <footer className="py-8 px-8 border-t border-[var(--border-glass)]">
                <div className="max-w-7xl mx-auto text-center text-sm text-[var(--text-muted)]">
                    <p>© 2026 SummarizeAI. All rights reserved.</p>
                </div>
            </footer>
        </main>
    );
}
