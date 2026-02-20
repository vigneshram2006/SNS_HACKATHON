"use client";
import React, { useState } from 'react';
import { useSession } from "next-auth/react";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
import { motion } from "framer-motion";

export default function SettingsPage() {
    const { data: session, status } = useSession();
    const router = useRouter();
    const [currency, setCurrency] = useState('USD ($)');

    useEffect(() => {
        if (status === "unauthenticated") {
            router.push("/");
        }
    }, [status, router]);

    const currencies = [
        'USD ($)', 'EUR (€)', 'GBP (£)', 'JPY (¥)', 'INR (₹)', 'CAD ($)', 'AUD ($)'
    ];

    if (status === "loading") return (
        <div className="flex flex-col items-center justify-center min-h-screen mesh-gradient text-white">
            <div className="animate-spin h-10 w-10 border-4 border-cyan-500 border-t-transparent rounded-full mb-4" />
            <div className="text-cyan-500 font-bold tracking-widest animate-pulse uppercase">Syncing Parameters...</div>
        </div>
    );

    return (
        <main className="min-h-screen mesh-gradient text-white pt-32 px-6">
            <div className="max-w-4xl mx-auto">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="flex items-center gap-6 mb-12"
                >
                    <div className="relative group">
                        <div className="absolute -inset-1 bg-gradient-to-tr from-cyan-500 to-purple-600 rounded-full blur opacity-25 group-hover:opacity-50 transition duration-1000 group-hover:duration-200"></div>
                        {session?.user?.image ? (
                            <img src={session.user.image} alt="Profile" className="relative w-24 h-24 rounded-full border-2 border-white/10 p-1 bg-black" />
                        ) : (
                            <div className="relative w-24 h-24 rounded-full border-2 border-white/10 flex items-center justify-center bg-white/5 font-black text-3xl">JS</div>
                        )}
                    </div>
                    <div>
                        <h1 className="text-5xl font-black bg-gradient-to-r from-white to-gray-500 bg-clip-text text-transparent uppercase tracking-tighter leading-none mb-2">Neural Config</h1>
                        <p className="text-gray-400 font-medium tracking-widest text-sm uppercase">Parameters for {session?.user?.name}</p>
                    </div>
                </motion.div>

                <div className="grid gap-6">
                    <motion.div
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: 0.1 }}
                        className="glass-card p-10 border border-white/5 group hover:border-cyan-500/20 transition-all"
                    >
                        <h3 className="text-[10px] font-black uppercase tracking-[0.3em] text-gray-500 mb-8 border-b border-white/5 pb-4">Global Preferences</h3>
                        <div className="space-y-10">
                            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                                <div>
                                    <p className="text-white font-black uppercase tracking-tight text-lg mb-1">Base Currency</p>
                                    <p className="text-gray-500 text-xs font-medium">Select your primary denomination for all calculations.</p>
                                </div>
                                <select
                                    value={currency}
                                    onChange={(e) => setCurrency(e.target.value)}
                                    className="bg-white/5 border border-white/10 rounded-xl px-4 py-3 outline-none focus:border-cyan-500 transition-all text-sm font-black uppercase tracking-widest min-w-[200px]"
                                >
                                    {currencies.map(c => (
                                        <option key={c} value={c} className="bg-slate-900 text-white">{c}</option>
                                    ))}
                                </select>
                            </div>

                            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                                <div>
                                    <p className="text-white font-black uppercase tracking-tight text-lg mb-1">Visual Theme</p>
                                    <p className="text-gray-500 text-xs font-medium">Cybernetic dark mode is optimized for neural focus.</p>
                                </div>
                                <button className="px-6 py-3 rounded-xl bg-cyan-500/10 text-cyan-400 border border-cyan-500/20 text-[10px] font-black uppercase tracking-widest cursor-not-allowed">
                                    Deep Space (Active)
                                </button>
                            </div>

                            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                                <div>
                                    <p className="text-white font-black uppercase tracking-tight text-lg mb-1">Notifications</p>
                                    <p className="text-gray-500 text-xs font-medium">Real-time alerts for significant capital movements.</p>
                                </div>
                                <div className="flex items-center gap-2">
                                    <div className="w-12 h-6 bg-cyan-500 rounded-full relative cursor-pointer shadow-lg shadow-cyan-500/20">
                                        <div className="absolute right-1 top-1 w-4 h-4 bg-white rounded-full"></div>
                                    </div>
                                    <span className="text-[10px] font-black text-white uppercase tracking-widest ml-2">Synced</span>
                                </div>
                            </div>
                        </div>
                    </motion.div>

                    <motion.div
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: 0.2 }}
                        className="glass-card p-10 border border-red-500/10 hover:border-red-500/30 transition-all group"
                    >
                        <h3 className="text-[10px] font-black uppercase tracking-[0.3em] text-red-400 mb-8 border-b border-red-500/5 pb-4">Security Protocol</h3>
                        <div className="flex items-center justify-between">
                            <div>
                                <p className="text-red-400 font-black uppercase tracking-tight text-lg mb-1 group-hover:text-red-300 transition-colors">Decommission Account</p>
                                <p className="text-gray-500 text-xs font-medium">Permanently erase all ledger history and neural patterns.</p>
                            </div>
                            <button className="px-6 py-3 rounded-xl bg-red-500/10 text-red-400 border border-red-500/20 text-[10px] font-black uppercase tracking-widest hover:bg-red-500 hover:text-black transition-all">
                                Purge
                            </button>
                        </div>
                    </motion.div>
                </div>
            </div>
        </main>
    );
}
