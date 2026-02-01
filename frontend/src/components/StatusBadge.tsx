'use client';

import { useState, useEffect } from 'react';
import { apiService, HealthResponse } from '@/lib/api';

interface StatusBadgeProps {
    className?: string;
}

export function StatusBadge({ className = '' }: StatusBadgeProps) {
    const [status, setStatus] = useState<'loading' | 'online' | 'offline'>('loading');
    const [health, setHealth] = useState<HealthResponse | null>(null);

    useEffect(() => {
        const checkStatus = async () => {
            try {
                const healthData = await apiService.checkHealth();
                setHealth(healthData);
                setStatus(healthData.models_loaded ? 'online' : 'offline');
            } catch {
                setStatus('offline');
            }
        };

        checkStatus();
        const interval = setInterval(checkStatus, 30000); // Check every 30 seconds
        return () => clearInterval(interval);
    }, []);

    const statusConfig = {
        loading: { class: 'status-loading', text: 'Checking...' },
        online: { class: 'status-online', text: 'Model Ready' },
        offline: { class: 'status-offline', text: 'Offline' },
    };

    const config = statusConfig[status];

    return (
        <div className={`status-badge ${config.class} ${className}`}>
            <span className="status-dot" />
            <span>{config.text}</span>
            {health?.uptime && status === 'online' && (
                <span className="text-xs opacity-70">
                    • {Math.floor(health.uptime / 60)}m uptime
                </span>
            )}
        </div>
    );
}

export default StatusBadge;
