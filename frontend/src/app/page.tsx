import { Header, Summarizer } from '@/components';

export default function Home() {
  return (
    <main className="min-h-screen flex flex-col">
      <Header />

      {/* Hero Section */}
      <section className="flex flex-col items-center text-center px-8 pt-8 pb-12">
        <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-[var(--bg-glass)] border border-[var(--border-glass)] text-sm text-[var(--text-secondary)] mb-6">
          <span className="w-2 h-2 rounded-full bg-gradient-to-r from-[#667eea] to-[#764ba2]" />
          Seq2Seq with Attention Mechanism
        </div>

        <h1 className="text-4xl md:text-6xl font-bold mb-4 leading-tight">
          Transform Text with
          <br />
          <span className="gradient-text">Intelligent AI</span>
        </h1>

        <p className="text-lg text-[var(--text-secondary)] max-w-2xl mb-8">
          Instantly distill lengthy articles into concise, meaningful summaries
          using our advanced deep learning model trained on thousands of documents.
        </p>

        {/* Feature Pills */}
        <div className="flex flex-wrap justify-center gap-3 mb-12">
          <div className="px-4 py-2 rounded-full bg-[rgba(102,126,234,0.1)] border border-[rgba(102,126,234,0.2)] text-sm">
            Real-time Processing
          </div>
          <div className="px-4 py-2 rounded-full bg-[rgba(0,212,255,0.1)] border border-[rgba(0,212,255,0.2)] text-sm">
            High Accuracy
          </div>
          <div className="px-4 py-2 rounded-full bg-[rgba(118,75,162,0.1)] border border-[rgba(118,75,162,0.2)] text-sm">
            Privacy First
          </div>
        </div>
      </section>

      {/* Summarizer Section */}
      <section className="flex-1 px-8 pb-16">
        <div className="max-w-7xl mx-auto">
          <Summarizer />
        </div>
      </section>

      {/* Features Section */}
      <section className="px-8 py-16 border-t border-[var(--border-glass)]">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-2xl font-bold text-center mb-12">
            Why <span className="gradient-text">SummarizeAI</span>?
          </h2>

          <div className="grid md:grid-cols-3 gap-6">
            <div className="feature-card">
              <div className="feature-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" />
                </svg>
              </div>
              <h3 className="text-lg font-semibold mb-2">Lightning Fast</h3>
              <p className="text-sm text-[var(--text-secondary)]">
                Get summaries in seconds, not minutes. Our optimized model delivers
                results with minimal latency.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <path d="M12 2L2 7l10 5 10-5-10-5z" />
                  <path d="M2 17l10 5 10-5" />
                  <path d="M2 12l10 5 10-5" />
                </svg>
              </div>
              <h3 className="text-lg font-semibold mb-2">Neural Intelligence</h3>
              <p className="text-sm text-[var(--text-secondary)]">
                Built on Seq2Seq architecture with attention mechanism, trained on
                high-quality article-summary pairs.
              </p>
            </div>

            <div className="feature-card">
              <div className="feature-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <circle cx="12" cy="12" r="3" />
                  <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z" />
                </svg>
              </div>
              <h3 className="text-lg font-semibold mb-2">Configurable</h3>
              <p className="text-sm text-[var(--text-secondary)]">
                Adjust beam width to balance between quality and speed.
                Full control over the summarization process.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-8 px-8 border-t border-[var(--border-glass)]">
        <div className="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4 text-sm text-[var(--text-muted)]">
          <p>© 2026 SummarizeAI. All rights reserved.</p>
          <div className="flex items-center gap-6">
            <span>Built with Next.js and Deep Learning</span>
          </div>
        </div>
      </footer>
    </main>
  );
}
