"use client";

import { useSession } from "next-auth/react";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import NavBar from "../../components/NavBar";
import { getTransactions } from "../../lib/api";
import { motion, AnimatePresence } from "framer-motion";
import TransactionModal from "../../components/TransactionModal";

export default function TransactionsPage() {
    const { data: session, status } = useSession();
    const router = useRouter();
    const [transactions, setTransactions] = useState([]);
    const [loading, setLoading] = useState(true);
    const [isModalOpen, setIsModalOpen] = useState(false);

    const fetchTx = async () => {
        try {
            const data = await getTransactions();
            setTransactions(data || []);
        } catch (e) {
            console.error(e);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        if (status === "unauthenticated") {
            router.push("/");
        } else if (status === "authenticated") {
            fetchTx();
        }
    }, [status, router]);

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
            <div className="text-cyan-500 font-bold tracking-widest animate-pulse uppercase">Syncing Ledger...</div>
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
                <div className="flex flex-col md:flex-row justify-between items-end gap-6 mb-12">
                    <motion.div variants={itemVariants}>
                        <h1 className="text-5xl font-black bg-gradient-to-r from-cyan-400 to-purple-500 bg-clip-text text-transparent uppercase tracking-tighter mb-2">Transaction History</h1>
                        <p className="text-gray-400 font-medium">Full immutable record of all capital movements.</p>
                    </motion.div>

                    <motion.button
                        variants={itemVariants}
                        whileHover={{ scale: 1.05 }}
                        whileTap={{ scale: 0.95 }}
                        onClick={() => setIsModalOpen(true)}
                        className="px-8 py-3.5 rounded-2xl bg-cyan-500 text-black font-black hover:bg-cyan-400 shadow-xl shadow-cyan-500/20 transition-all flex items-center gap-3 uppercase tracking-widest text-xs"
                    >
                        <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
                            <path fillRule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clipRule="evenodd" />
                        </svg>
                        New Entry
                    </motion.button>
                </div>

                <motion.div variants={itemVariants} className="glass-card overflow-hidden border border-white/5 shadow-2xl bg-white/[0.02]">
                    <div className="overflow-x-auto custom-scrollbar">
                        <table className="w-full text-left">
                            <thead className="bg-white/[0.03] text-[10px] uppercase font-black tracking-[0.2em] text-gray-500 border-b border-white/5">
                                <tr>
                                    <th className="px-8 py-6">Timestamp</th>
                                    <th className="px-8 py-6">Classification</th>
                                    <th className="px-8 py-6">Description / Entity</th>
                                    <th className="px-8 py-6 text-right">Value (USD)</th>
                                </tr>
                            </thead>
                            <tbody className="divide-y divide-white/[0.03]">
                                <AnimatePresence>
                                    {transactions.map((tx: any, idx: number) => (
                                        <motion.tr
                                            key={tx.id}
                                            initial={{ opacity: 0, x: -10 }}
                                            animate={{ opacity: 1, x: 0 }}
                                            transition={{ delay: idx * 0.05 }}
                                            className="hover:bg-white/[0.02] transition-colors group cursor-default"
                                        >
                                            <td className="px-8 py-6 whitespace-nowrap text-sm font-medium text-gray-400 group-hover:text-white transition-colors">
                                                {new Date(tx.date).toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' })}
                                            </td>
                                            <td className="px-8 py-6">
                                                <span className={`px-4 py-1.5 rounded-full text-[10px] font-black uppercase tracking-widest border ${tx.type === 'income'
                                                    ? 'bg-green-500/10 text-green-400 border-green-500/20'
                                                    : 'bg-red-500/10 text-red-400 border-red-500/20'
                                                    }`}>
                                                    {tx.category}
                                                </span>
                                            </td>
                                            <td className="px-8 py-6 text-sm font-black text-white uppercase tracking-tight">
                                                {tx.description}
                                            </td>
                                            <td className={`px-8 py-6 text-right font-black text-lg tabular-nums ${tx.type === 'income' ? 'text-green-400' : 'text-red-400'
                                                }`}>
                                                {tx.type === 'income' ? '+' : '-'}${tx.amount.toLocaleString()}
                                            </td>
                                        </motion.tr>
                                    ))}
                                </AnimatePresence>
                            </tbody>
                        </table>
                    </div>
                    {transactions.length === 0 && (
                        <div className="text-center py-24">
                            <p className="text-[10px] font-black uppercase tracking-[0.3em] text-gray-600">No Ledger Entries Detected</p>
                        </div>
                    )}
                </motion.div>

                <TransactionModal
                    isOpen={isModalOpen}
                    onClose={() => setIsModalOpen(false)}
                    onTransactionAdded={fetchTx}
                />
            </motion.div>
        </div>
    );
}
