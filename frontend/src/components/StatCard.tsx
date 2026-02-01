'use client';

interface StatCardProps {
    value: string | number;
    label: string;
    icon?: React.ReactNode;
    className?: string;
}

export function StatCard({ value, label, icon, className = '' }: StatCardProps) {
    return (
        <div className={`stat-item ${className}`}>
            {icon && <div className="mb-2 text-2xl">{icon}</div>}
            <span className="stat-value">{value}</span>
            <span className="stat-label">{label}</span>
        </div>
    );
}

interface StatsGridProps {
    originalLength: number;
    summaryLength: number;
    compressionRatio: number;
    processingTime: number;
}

export function StatsGrid({
    originalLength,
    summaryLength,
    compressionRatio,
    processingTime,
}: StatsGridProps) {
    return (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6">
            <StatCard
                value={originalLength.toLocaleString()}
                label="Original Chars"
            />
            <StatCard
                value={summaryLength.toLocaleString()}
                label="Summary Chars"
            />
            <StatCard
                value={`${(compressionRatio * 100).toFixed(1)}%`}
                label="Compression"
            />
            <StatCard
                value={`${(processingTime / 1000).toFixed(2)}s`}
                label="Processing"
            />
        </div>
    );
}

export default StatCard;
