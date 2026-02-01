'use client';

import Link from 'next/link';
import StatusBadge from './StatusBadge';

export function Header() {
    return (
        <header className="w-full py-6 px-8">
            <div className="max-w-7xl mx-auto flex items-center justify-between">
                {/* Logo */}
                <Link href="/" className="flex items-center gap-3 group">
                    <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-[#667eea] to-[#764ba2] flex items-center justify-center text-xl font-bold shadow-lg shadow-purple-500/20 transition-transform group-hover:scale-110">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
                            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                            <polyline points="14 2 14 8 20 8" />
                            <line x1="16" y1="13" x2="8" y2="13" />
                            <line x1="16" y1="17" x2="8" y2="17" />
                        </svg>
                    </div>
                    <div>
                        <h1 className="text-xl font-bold gradient-text">SummarizeAI</h1>
                        <p className="text-xs text-[var(--text-muted)]">Powered by Deep Learning</p>
                    </div>
                </Link>

                {/* Navigation */}
                <nav className="hidden md:flex items-center gap-6">
                    <Link href="/" className="nav-link">
                        Home
                    </Link>
                    <Link href="/batch" className="nav-link">
                        Batch Mode
                    </Link>
                    <Link href="/about" className="nav-link">
                        About
                    </Link>
                </nav>

                {/* Status */}
                <StatusBadge />
            </div>
        </header>
    );
}

export default Header;
