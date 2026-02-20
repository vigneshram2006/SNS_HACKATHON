"use client";
import React, { useState, useEffect, useCallback } from 'react';
import NavBar from '../../components/NavBar';
import { useSession } from "next-auth/react";
import { useRouter } from "next/navigation";
import { getGoals, createGoal, aiGenerateGoal } from '../../lib/api';
import { motion, AnimatePresence } from 'framer-motion';

export default function GoalsPage() {
    const { data: session, status } = useSession();
    const router = useRouter();
    const [goals, setGoals] = useState([]);
    const [loading, setLoading] = useState(true);
    const [aiInput, setAiInput] = useState("");
    const [aiLoading, setAiLoading] = useState(false);

    const fetchGoals = useCallback(async () => {
        try {
            const data = await getGoals();
            setGoals(data);
        } catch (e) {
            console.error(e);
        } finally {
            setLoading(false);
        }
    }, []);

    useEffect(() => {
        if (status === "unauthenticated") {
            router.push("/");
        } else if (status === "authenticated") {
            fetchGoals();
        }
    }, [status, router, fetchGoals]);

    const handleAiSuggest = async () => {
        if (!aiInput) return;
        setAiLoading(true);
        try {
            const suggestion = await aiGenerateGoal(aiInput);
            await createGoal({
                title: suggestion.title,
                target_amount: suggestion.target_amount,
                deadline: suggestion.deadline,
                current_amount: 0
            });
            setAiInput("");
            fetchGoals();
        } catch (e) {
            console.error(e);
        } finally {
            setAiLoading(false);
        }
    };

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
            <div className="animate-spin h-10 w-10 border-4 border-cyan-500 border-t-transparent rounded-full mb-4" />
            <div className="text-cyan-500 font-bold tracking-widest animate-pulse">LOADING DREAMS...</div>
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
                <motion.div variants={itemVariants} className="flex flex-col md:flex-row justify-between items-start gap-8 mb-12">
                    <div className="flex-1">
                        <h1 className="text-5xl font-black mb-4 bg-gradient-to-r from-cyan-400 to-purple-500 bg-clip-text text-transparent uppercase tracking-tighter">AI Goal Tracking</h1>
                        <p className="text-gray-400 font-medium">Tell the AI what you want to achieve, and we'll help you plan it.</p>
                    </div>

                    <motion.div variants={itemVariants} className="w-full md:w-96 glass-card p-6 border border-cyan-500/30 shadow-xl shadow-cyan-500/10">
                        <h3 className="text-lg font-black mb-4 text-cyan-400 uppercase tracking-widest">AI Goal Assistant</h3>
                        <div className="flex flex-col gap-3">
                            <textarea
                                value={aiInput}
                                onChange={(e) => setAiInput(e.target.value)}
                                placeholder="e.g. I want to save for a Tesla Model 3 by next summer"
                                className="bg-white/5 border border-white/10 rounded-xl p-4 text-sm focus:border-cyan-500 outline-none h-24 resize-none transition-all"
                            />
                            <button
                                onClick={handleAiSuggest}
                                disabled={aiLoading}
                                className="bg-cyan-500 text-black font-black py-3 rounded-xl hover:bg-cyan-400 transition-all flex items-center justify-center gap-2 uppercase tracking-widest text-xs"
                            >
                                {aiLoading ? <div className="animate-spin h-4 w-4 border-2 border-black border-t-transparent rounded-full" /> : "Initiate Planning"}
                            </button>
                        </div>
                    </motion.div>
                </motion.div>

                <motion.div variants={containerVariants} className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                    <AnimatePresence>
                        {goals.map((goal: any, idx: number) => (
                            <motion.div
                                key={goal.id}
                                variants={itemVariants}
                                whileHover={{ y: -10, scale: 1.02 }}
                                className="glass-card p-8 border border-white/5 hover:border-cyan-500/30 transition-all relative overflow-hidden group"
                            >
                                <div className="absolute top-0 left-0 w-1 h-full bg-gradient-to-b from-cyan-500 to-purple-500 opacity-0 group-hover:opacity-100 transition-opacity" />

                                <div className="flex justify-between items-start mb-6">
                                    <h4 className="text-2xl font-black text-white uppercase tracking-tighter group-hover:text-cyan-400 transition-colors">{goal.title}</h4>
                                    <span className="text-[10px] font-black text-gray-500 uppercase tracking-widest bg-white/5 px-2 py-1 rounded">{new Date(goal.deadline).toLocaleDateString()}</span>
                                </div>

                                <div className="mb-6">
                                    <div className="flex justify-between text-xs font-black uppercase tracking-widest mb-3">
                                        <span className="text-gray-500">Capital Progress</span>
                                        <span className="text-cyan-400">${goal.current_amount} / ${goal.target_amount}</span>
                                    </div>
                                    <div className="h-1.5 w-full bg-white/5 rounded-full overflow-hidden">
                                        <motion.div
                                            initial={{ width: 0 }}
                                            animate={{ width: `${Math.min(100, (goal.current_amount / goal.target_amount) * 100)}%` }}
                                            transition={{ duration: 1, delay: 0.5 }}
                                            className="h-full bg-gradient-to-r from-cyan-500 to-purple-500 shadow-[0_0_15px_rgba(34,211,238,0.5)]"
                                        />
                                    </div>
                                </div>

                                <div className="flex items-center gap-3 text-[10px] text-gray-400 font-bold uppercase tracking-[0.15em] pt-4 border-t border-white/5">
                                    <div className="w-2 h-2 rounded-full bg-cyan-500 animate-pulse" />
                                    AI Insight: Optimal trajectory detected.
                                </div>
                            </motion.div>
                        ))}
                    </AnimatePresence>

                    {goals.length === 0 && !loading && (
                        <motion.div
                            variants={itemVariants}
                            className="col-span-full py-24 text-center glass-card border-dashed border-white/10 opacity-60"
                        >
                            <p className="text-sm font-black uppercase tracking-[0.3em]">No Target Vectors Found</p>
                            <p className="text-xs text-gray-600 mt-2">Awaiting AI Assistant Input...</p>
                        </motion.div>
                    )}
                </motion.div>
            </motion.div>
        </div>
    );
}
