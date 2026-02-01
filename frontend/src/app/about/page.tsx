'use client';

import { useState, useEffect } from 'react';
import { Header } from '@/components';
import { apiService, ModelInfo } from '@/lib/api';

export default function AboutPage() {
    const [modelInfo, setModelInfo] = useState<ModelInfo | null>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchModelInfo = async () => {
            try {
                const info = await apiService.getModelInfo();
                setModelInfo(info);
            } catch (error) {
                console.error('Failed to fetch model info:', error);
            } finally {
                setLoading(false);
            }
        };

        fetchModelInfo();
    }, []);

    return (
        <main className="min-h-screen flex flex-col">
            <Header />

            {/* Hero Section */}
            <section className="text-center px-8 pt-8 pb-16">
                <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-[var(--bg-glass)] border border-[var(--border-glass)] text-sm text-[var(--text-secondary)] mb-6">
                    <span className="w-2 h-2 rounded-full bg-gradient-to-r from-[#667eea] to-[#764ba2]" />
                    About the Project
                </div>

                <h1 className="text-3xl md:text-5xl font-bold mb-4">
                    About <span className="gradient-text">SummarizeAI</span>
                </h1>

                <p className="text-lg text-[var(--text-secondary)] max-w-2xl mx-auto">
                    An advanced text summarization system built with deep learning,
                    designed to extract the most important information from any text.
                </p>
            </section>

            {/* Architecture Section */}
            <section className="px-8 pb-16">
                <div className="max-w-4xl mx-auto">
                    <div className="glass-card p-8">
                        <h2 className="text-2xl font-bold mb-8 flex items-center gap-3">
                            <span className="w-12 h-12 flex items-center justify-center rounded-xl bg-gradient-to-br from-[#667eea] to-[#764ba2]">
                                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                                    <path d="M12 2L2 7l10 5 10-5-10-5z" />
                                    <path d="M2 17l10 5 10-5" />
                                    <path d="M2 12l10 5 10-5" />
                                </svg>
                            </span>
                            Model Architecture
                        </h2>

                        <div className="grid md:grid-cols-2 gap-6 mb-8">
                            {/* Encoder */}
                            <div className="p-6 rounded-xl bg-[rgba(0,0,0,0.3)] border border-[var(--border-glass)]">
                                <h3 className="text-lg font-semibold mb-3 gradient-text">
                                    Encoder
                                </h3>
                                <ul className="space-y-2 text-sm text-[var(--text-secondary)]">
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#667eea]">-</span>
                                        Embedding Layer
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#667eea]">-</span>
                                        Bidirectional LSTM
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#667eea]">-</span>
                                        Dropout Regularization
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#667eea]">-</span>
                                        Hidden State Output
                                    </li>
                                </ul>
                            </div>

                            {/* Decoder */}
                            <div className="p-6 rounded-xl bg-[rgba(0,0,0,0.3)] border border-[var(--border-glass)]">
                                <h3 className="text-lg font-semibold mb-3 gradient-text-alt">
                                    Decoder
                                </h3>
                                <ul className="space-y-2 text-sm text-[var(--text-secondary)]">
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#ff6b9d]">-</span>
                                        Embedding Layer
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#ff6b9d]">-</span>
                                        LSTM with Attention
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#ff6b9d]">-</span>
                                        Bahdanau Attention
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="text-[#ff6b9d]">-</span>
                                        Dense Output Layer
                                    </li>
                                </ul>
                            </div>
                        </div>

                        {/* Attention Mechanism */}
                        <div className="p-6 rounded-xl bg-gradient-to-r from-[rgba(102,126,234,0.1)] to-[rgba(118,75,162,0.1)] border border-[var(--border-glass)]">
                            <h3 className="text-lg font-semibold mb-3">
                                Attention Mechanism
                            </h3>
                            <p className="text-sm text-[var(--text-secondary)] leading-relaxed">
                                Our model uses <strong>Bahdanau (Additive) Attention</strong>, which allows
                                the decoder to focus on different parts of the input text when generating
                                each word of the summary. This mechanism computes attention weights using a
                                learned alignment function, enabling the model to capture long-range
                                dependencies and produce more accurate summaries.
                            </p>
                        </div>
                    </div>
                </div>
            </section>

            {/* Model Info Section */}
            <section className="px-8 pb-16">
                <div className="max-w-4xl mx-auto">
                    <div className="glass-card p-8">
                        <h2 className="text-2xl font-bold mb-8 flex items-center gap-3">
                            <span className="w-12 h-12 flex items-center justify-center rounded-xl bg-gradient-to-br from-[#00d4ff] to-[#667eea]">
                                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                                    <line x1="18" y1="20" x2="18" y2="10" />
                                    <line x1="12" y1="20" x2="12" y2="4" />
                                    <line x1="6" y1="20" x2="6" y2="14" />
                                </svg>
                            </span>
                            Model Information
                        </h2>

                        {loading ? (
                            <div className="flex items-center justify-center py-12">
                                <div className="spinner" />
                                <span className="ml-3 text-[var(--text-muted)]">Loading model info...</span>
                            </div>
                        ) : modelInfo ? (
                            <div className="grid gap-4">
                                <div className="flex justify-between items-center py-3 border-b border-[var(--border-glass)]">
                                    <span className="text-[var(--text-muted)]">Model Name</span>
                                    <span className="font-semibold">{modelInfo.name}</span>
                                </div>
                                <div className="flex justify-between items-center py-3 border-b border-[var(--border-glass)]">
                                    <span className="text-[var(--text-muted)]">Architecture</span>
                                    <span className="font-semibold">{modelInfo.architecture}</span>
                                </div>
                                <div className="flex justify-between items-center py-3 border-b border-[var(--border-glass)]">
                                    <span className="text-[var(--text-muted)]">Tokenizers Loaded</span>
                                    <span className={`font-semibold ${modelInfo.tokenizers_loaded ? 'text-green-400' : 'text-red-400'}`}>
                                        {modelInfo.tokenizers_loaded ? 'Yes' : 'No'}
                                    </span>
                                </div>
                                <div className="py-3">
                                    <span className="text-[var(--text-muted)]">Description</span>
                                    <p className="mt-2 text-sm text-[var(--text-secondary)]">
                                        {modelInfo.description}
                                    </p>
                                </div>
                            </div>
                        ) : (
                            <div className="text-center py-12 text-[var(--text-muted)]">
                                <p>Unable to load model information.</p>
                                <p className="text-sm mt-2">Make sure the backend API is running.</p>
                            </div>
                        )}
                    </div>
                </div>
            </section>

            {/* Tech Stack Section */}
            <section className="px-8 pb-16">
                <div className="max-w-4xl mx-auto">
                    <div className="glass-card p-8">
                        <h2 className="text-2xl font-bold mb-8 flex items-center gap-3">
                            <span className="w-12 h-12 flex items-center justify-center rounded-xl bg-gradient-to-br from-[#ff6b9d] to-[#ff9a56]">
                                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                                    <circle cx="12" cy="12" r="3" />
                                    <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z" />
                                </svg>
                            </span>
                            Technology Stack
                        </h2>

                        <div className="grid md:grid-cols-2 gap-6">
                            {/* Backend */}
                            <div>
                                <h3 className="text-lg font-semibold mb-4 text-[var(--text-secondary)]">
                                    Backend
                                </h3>
                                <div className="space-y-3">
                                    {[
                                        { name: 'Node.js / Express.js', desc: 'API Server' },
                                        { name: 'Python', desc: 'Inference Engine' },
                                        { name: 'TensorFlow / Keras', desc: 'Deep Learning Framework' },
                                    ].map((tech, i) => (
                                        <div key={i} className="flex items-center gap-3 p-3 rounded-lg bg-[rgba(0,0,0,0.2)]">
                                            <div className="w-2 h-2 rounded-full bg-gradient-to-r from-[#667eea] to-[#764ba2]" />
                                            <div>
                                                <div className="font-medium text-sm">{tech.name}</div>
                                                <div className="text-xs text-[var(--text-muted)]">{tech.desc}</div>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            </div>

                            {/* Frontend */}
                            <div>
                                <h3 className="text-lg font-semibold mb-4 text-[var(--text-secondary)]">
                                    Frontend
                                </h3>
                                <div className="space-y-3">
                                    {[
                                        { name: 'Next.js 16', desc: 'React Framework' },
                                        { name: 'TypeScript', desc: 'Type Safety' },
                                        { name: 'Tailwind CSS', desc: 'Styling' },
                                    ].map((tech, i) => (
                                        <div key={i} className="flex items-center gap-3 p-3 rounded-lg bg-[rgba(0,0,0,0.2)]">
                                            <div className="w-2 h-2 rounded-full bg-gradient-to-r from-[#00d4ff] to-[#667eea]" />
                                            <div>
                                                <div className="font-medium text-sm">{tech.name}</div>
                                                <div className="text-xs text-[var(--text-muted)]">{tech.desc}</div>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            </div>
                        </div>
                    </div>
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
