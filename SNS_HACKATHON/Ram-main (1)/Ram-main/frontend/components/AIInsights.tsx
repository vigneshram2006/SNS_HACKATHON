"use client";

import { useState } from 'react';
import { generateInsights } from '../lib/api';
import { motion, AnimatePresence } from 'framer-motion';

export default function AIInsights() {
    const [insights, setInsights] = useState<string | null>(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleGenerate = async () => {
        setLoading(true);
        setError(null);
        try {
            const data = await generateInsights();
            if (data && data.insights) {
                setInsights(data.insights);
            } else {
                setError("Failed to generate insights.");
            }
        } catch (err) {
            setError("An error occurred while connecting to AI.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="glass-card p-6 mt-8 max-w-2xl mx-auto shadow-lg border border-purple-500/20">
            <div className="flex justify-between items-center mb-4">
                <h3 className="text-2xl font-bold bg-gradient-to-r from-purple-400 to-pink-600 bg-clip-text text-transparent">
                    AI Financial Reports
                </h3>
                <button
                    onClick={handleGenerate}
                    disabled={loading}
                    className={`px-4 py-2 rounded-full font-semibold transition-all shadow-md ${loading
                            ? 'bg-gray-700 text-gray-400 cursor-not-allowed'
                            : 'bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-500 hover:to-pink-500 text-white shadow-purple-500/30'
                        }`}
                >
                    {loading ? 'Generating...' : 'Analyze My Finances'}
                </button>
            </div>

            <AnimatePresence>
                {loading && (
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        exit={{ opacity: 0 }}
                        className="flex justify-center items-center py-8"
                    >
                        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-500"></div>
                        <span className="ml-3 text-purple-300">Consulting AI Advisor...</span>
                    </motion.div>
                )}

                {error && (
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        className="text-red-400 bg-red-900/20 p-3 rounded border border-red-500/30"
                    >
                        {error}
                    </motion.div>
                )}

                {insights && !loading && (
                    <motion.div
                        initial={{ opacity: 0, y: 10 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="bg-black/30 p-4 rounded-lg border border-purple-500/10"
                    >
                        <h4 className="text-lg font-semibold text-purple-200 mb-2">Strategic Insights:</h4>
                        <ul className="list-disc pl-5 space-y-2 text-gray-300">
                            {insights.split('\n').map((line, idx) => (
                                line.trim() && <li key={idx} className="leading-relaxed">{line.replace(/^\d+\.\s*/, '').replace(/^- /, '')}</li>
                            ))}
                        </ul>
                    </motion.div>
                )}
            </AnimatePresence>
        </div>
    );
}
