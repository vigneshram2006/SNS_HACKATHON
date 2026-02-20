"use client";

import { useState } from 'react';
import { addTransaction } from '../lib/api';
import { motion, AnimatePresence } from 'framer-motion';

export default function TransactionForm({ onTransactionAdded }: { onTransactionAdded: () => void }) {
    const [formData, setFormData] = useState({
        amount: '',
        description: '',
        category: '', // optional manual override
        type: 'expense',
        date: new Date().toISOString().split('T')[0],
    });

    const [loading, setLoading] = useState(false);
    const [success, setSuccess] = useState(false);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setLoading(true);
        setSuccess(false);

        try {
            await addTransaction({
                ...formData,
                amount: parseFloat(formData.amount),
            });
            setSuccess(true);
            setFormData({ ...formData, amount: '', description: '', category: '' });
            onTransactionAdded(); // Trigger refresh
        } catch (error) {
            console.error(error);
        } finally {
            setLoading(false);
            setTimeout(() => setSuccess(false), 3000);
        }
    }

    return (
        <div className="p-8">
            <h3 className="text-2xl font-black mb-6 bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent uppercase tracking-tighter">Add Transaction</h3>
            <form onSubmit={handleSubmit} className="space-y-4">
                <div>
                    <label className="block text-sm font-medium text-gray-400 mb-1">Description</label>
                    <input
                        type="text"
                        required
                        className="w-full bg-white/5 border border-gray-600 rounded px-3 py-2 text-white focus:outline-none focus:border-cyan-400"
                        placeholder="e.g. Starbucks Coffee"
                        value={formData.description}
                        onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                    />
                </div>

                <div className="grid grid-cols-2 gap-4">
                    <div>
                        <label className="block text-sm font-medium text-gray-400 mb-1">Amount ($)</label>
                        <input
                            type="number"
                            step="0.01"
                            required
                            className="w-full bg-white/5 border border-gray-600 rounded px-3 py-2 text-white focus:outline-none focus:border-cyan-400"
                            placeholder="0.00"
                            value={formData.amount}
                            onChange={(e) => setFormData({ ...formData, amount: e.target.value })}
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-400 mb-1">Type</label>
                        <select
                            className="w-full bg-black/40 border border-gray-600 rounded px-3 py-2 text-white focus:outline-none focus:border-cyan-400"
                            value={formData.type}
                            onChange={(e) => setFormData({ ...formData, type: e.target.value })}
                        >
                            <option value="expense">Expense</option>
                            <option value="income">Income</option>
                        </select>
                    </div>
                </div>

                <button
                    type="submit"
                    disabled={loading}
                    className={`w-full py-2 rounded font-bold transition-all ${loading ? 'bg-gray-600 cursor-not-allowed' : 'bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white'}`}
                >
                    {loading ? 'Processing...' : 'Add Transaction'}
                </button>

                <AnimatePresence>
                    {success && (
                        <motion.div
                            initial={{ opacity: 0, y: 10 }}
                            animate={{ opacity: 1, y: 0 }}
                            exit={{ opacity: 0 }}
                            className="text-green-400 text-sm text-center mt-2"
                        >
                            Transaction Added Successfully!
                        </motion.div>
                    )}
                </AnimatePresence>
            </form>
        </div>
    );
}
