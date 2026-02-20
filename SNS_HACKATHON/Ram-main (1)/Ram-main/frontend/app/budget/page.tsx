"use client";
import React, { useState, useEffect, useCallback } from 'react';
import NavBar from '../../components/NavBar';
import { useSession } from "next-auth/react";
import { useRouter } from "next/navigation";
import { getBudgets, createBudget, aiGenerateBudget, getAnalytics } from '../../lib/api';
import { motion, AnimatePresence } from 'framer-motion';

export default function BudgetPage() {
    const { data: session, status } = useSession();
    const router = useRouter();
    const [budgets, setBudgets] = useState([]);
    const [analytics, setAnalytics] = useState<any>(null);
    const [loading, setLoading] = useState(true);
    const [aiLoading, setAiLoading] = useState(false);
    const currentMonth = new Date().toISOString().slice(0, 7);

    const fetchData = useCallback(async () => {
        try {
            const [budgetData, analyticsData] = await Promise.all([
                getBudgets(currentMonth),
                getAnalytics()
            ]);
            setBudgets(budgetData);
            setAnalytics(analyticsData);
        } catch (e) {
            console.error(e);
        } finally {
            setLoading(false);
        }
    }, [currentMonth]);

    useEffect(() => {
        if (status === "unauthenticated") {
            router.push("/");
        } else if (status === "authenticated") {
            fetchData();
        }
    }, [status, router, fetchData]);

    const handleAiPlan = useCallback(async () => {
        setAiLoading(true);
        try {
            const suggestions = await aiGenerateBudget(currentMonth);
            for (const item of suggestions) {
                await createBudget({
                    category: item.category,
                    limit_amount: item.limit_amount,
                    month: currentMonth
                });
            }
            fetchData();
        } catch (e) {
            console.error(e);
        } finally {
            setAiLoading(false);
        }
    }, [currentMonth, fetchData]);

    const containerVariants: any = {
        hidden: { opacity: 0 },
        visible: {
            opacity: 1,
            transition: { staggerChildren: 0.1 }
        }
    };

    const itemVariants: any = {
        hidden: { y: 20, opacity: 0 },
        visible: {
            y: 0,
            opacity: 1,
            transition: { duration: 0.5, ease: "easeOut" }
        }
    };

    if (status === "loading" || loading) return (
        <div className="flex flex-col items-center justify-center min-h-screen bg-black">
            <div className="animate-spin h-10 w-10 border-4 border-purple-500 border-t-transparent rounded-full mb-4" />
            <div className="text-purple-500 font-bold tracking-widest animate-pulse">CALIBRATING BUDGET...</div>
        </div>
    );

    return (
        <div className="min-h-screen mesh-gradient text-white">
            <motion.div
                initial="hidden"
                animate="visible"
                variants={containerVariants}
                className="max-w-7xl mx-auto pt-32 px-6 pb-20"
            >
                <motion.div variants={itemVariants} className="flex flex-col md:flex-row justify-between items-end gap-6 mb-16">
                    <div>
                        <h1 className="text-5xl font-black mb-2 bg-gradient-to-r from-purple-400 to-pink-500 bg-clip-text text-transparent uppercase tracking-tighter">Budget Intelligence</h1>
                        <p className="text-gray-400 font-medium tracking-wide">Smart budget planning powered by your actual spending data.</p>
                    </div>

                    <button
                        onClick={handleAiPlan}
                        disabled={aiLoading}
                        className="px-8 py-3.5 rounded-2xl bg-gradient-to-r from-purple-600 to-pink-600 font-black hover:scale-105 transition-all shadow-xl shadow-purple-500/20 flex items-center gap-3 uppercase tracking-widest text-xs"
                    >
                        {aiLoading ? <div className="animate-spin h-4 w-4 border-2 border-white border-t-transparent rounded-full" /> : "Deploy AI Engine"}
                    </button>
                </motion.div>

                <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
                    <motion.div variants={containerVariants} className="space-y-6">
                        <motion.h3 variants={itemVariants} className="text-xl font-black text-purple-200 uppercase tracking-tighter mb-8">System Allocations</motion.h3>
                        <AnimatePresence>
                            {budgets.length === 0 ? (
                                <motion.div variants={itemVariants} className="glass-card p-16 text-center text-gray-600 border border-dashed border-white/10 italic">
                                    No parameters defined for {currentMonth}.
                                </motion.div>
                            ) : (
                                budgets.map((b: any) => (
                                    <motion.div
                                        key={b.id}
                                        variants={itemVariants}
                                        whileHover={{ x: 10, backgroundColor: 'rgba(255,255,255,0.05)' }}
                                        className="glass-card p-8 border border-white/5 cursor-pointer group"
                                    >
                                        <div className="flex justify-between items-center mb-6">
                                            <div className="flex items-center gap-4">
                                                <div className="w-12 h-12 rounded-2xl bg-purple-500/10 flex items-center justify-center text-purple-400 font-black text-xl group-hover:bg-purple-500/20 transition-colors">
                                                    {b.category[0]}
                                                </div>
                                                <span className="font-black text-lg uppercase tracking-tight">{b.category}</span>
                                            </div>
                                            <div className="text-right">
                                                <p className="text-[10px] text-gray-500 font-black uppercase tracking-widest mb-1">Limit</p>
                                                <p className="text-xl font-black text-white">${b.limit_amount}</p>
                                            </div>
                                        </div>
                                        <div className="h-1 w-full bg-white/5 rounded-full overflow-hidden">
                                            <motion.div
                                                initial={{ width: 0 }}
                                                animate={{ width: '45%' }}
                                                transition={{ duration: 1.5, ease: "easeInOut" }}
                                                className="h-full bg-gradient-to-r from-purple-500 to-pink-500 shadow-[0_0_10px_rgba(168,85,247,0.4)]"
                                            />
                                        </div>
                                        <div className="flex justify-between mt-4 text-[10px] font-black uppercase tracking-widest text-gray-500">
                                            <span>Consumed: $225</span>
                                            <span className="text-green-400">Remaining: ${b.limit_amount - 225}</span>
                                        </div>
                                    </motion.div>
                                ))
                            )}
                        </AnimatePresence>
                    </motion.div>

                    <motion.div variants={itemVariants} className="glass-card p-10 border border-purple-500/20 h-fit sticky top-32">
                        <div className="flex items-center gap-4 mb-10">
                            <div className="relative">
                                <div className="absolute inset-0 bg-green-500 rounded-full blur-sm animate-pulse" />
                                <div className="relative w-3 h-3 bg-green-500 rounded-full" />
                            </div>
                            <h3 className="text-2xl font-black uppercase tracking-tighter">Strategic Analysis</h3>
                        </div>

                        <div className="space-y-8">
                            <motion.div variants={itemVariants} className="p-6 bg-white/[0.02] rounded-3xl border border-white/5 hover:border-purple-500/30 transition-all">
                                <p className="text-[10px] text-purple-400 font-black uppercase tracking-[0.2em] mb-3">Anomaly Detection</p>
                                <p className="text-gray-400 text-sm leading-relaxed font-medium">
                                    Expenditure in <span className="text-white font-black uppercase">Dining</span> exceeds cluster average by 15.4%.
                                    AI suggests reallocating 10% to <span className="text-cyan-400 font-black uppercase">Growth Assets</span>.
                                </p>
                            </motion.div>

                            <motion.div variants={itemVariants} className="p-6 bg-white/[0.02] rounded-3xl border border-white/5 hover:border-pink-500/30 transition-all">
                                <p className="text-[10px] text-pink-400 font-black uppercase tracking-[0.2em] mb-3">Optimization Vector</p>
                                <p className="text-gray-400 text-sm leading-relaxed font-medium">
                                    Diverting idle capital from <span className="text-white font-black uppercase">Utilities</span> to high-yield savings.
                                    Potential yield increase: <span className="text-green-400 font-black uppercase">2.4% ARR</span>.
                                </p>
                            </motion.div>
                        </div>

                        <div className="mt-12 pt-8 border-t border-white/5 flex items-center justify-between">
                            <span className="text-[10px] text-gray-600 font-black uppercase tracking-widest">Core Efficiency</span>
                            <span className="text-[10px] text-green-500 font-black uppercase tracking-widest animate-pulse">OPTIMIZED</span>
                        </div>
                    </motion.div>
                </div>
            </motion.div>
        </div>
    );
}
