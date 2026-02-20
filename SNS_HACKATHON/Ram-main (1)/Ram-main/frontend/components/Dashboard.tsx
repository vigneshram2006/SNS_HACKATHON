"use client";

import { useEffect, useState, useCallback } from 'react';
import { Chart as ChartJS, ArcElement, Tooltip, Legend, CategoryScale, LinearScale, PointElement, LineElement, Filler } from 'chart.js';
import { Doughnut, Line } from 'react-chartjs-2';
import { getAnalytics, getTransactions } from '../lib/api';
import { motion } from 'framer-motion';
import jsPDF from 'jspdf';
import autoTable from 'jspdf-autotable';
import TransactionModal from './TransactionModal';

ChartJS.register(
    ArcElement, Tooltip, Legend, CategoryScale, LinearScale, PointElement, LineElement, Filler
);

export default function Dashboard() {
    const [data, setData] = useState<any>(null);
    const [transactions, setTransactions] = useState([]);
    const [loading, setLoading] = useState(true);
    const [isModalOpen, setIsModalOpen] = useState(false);

    const fetchData = useCallback(async () => {
        try {
            const [analyticsData, txData] = await Promise.all([
                getAnalytics(),
                getTransactions()
            ]);

            // Detailed Sample Data for Graph
            const sampleChartData = {
                labels: ['January', 'February', 'March', 'April', 'May', 'June'],
                income: [4500, 5200, 4800, 5900, 6100, 6500],
                expense: [3200, 3100, 4200, 3800, 4000, 4200]
            };

            const finalData = analyticsData || {
                total_income: 6500,
                total_expense: 4200,
                net_savings: 2300,
                health_score: 82,
                chart_data: sampleChartData
            };

            // Ensure chart_data is present for the graph to work
            if (!finalData.chart_data || !finalData.chart_data.labels) {
                finalData.chart_data = sampleChartData;
            }

            setData(finalData);
            setTransactions(txData || []);
        } catch (e) {
            console.error(e);
        } finally {
            setLoading(false);
        }
    }, []);

    useEffect(() => {
        fetchData();
    }, [fetchData]);

    const downloadPDF = () => {
        const doc = new jsPDF();
        doc.setFontSize(20);
        doc.text("Financial Report", 14, 22);
        doc.setFontSize(12);
        doc.text(`Total Income: $${data?.total_income}`, 14, 32);
        doc.text(`Total Expenses: $${data?.total_expense}`, 14, 38);
        doc.text(`Net Savings: $${data?.net_savings}`, 14, 44);
        doc.text(`Health Score: ${data?.health_score}/100`, 14, 50);

        const tableColumn = ["Date", "Description", "Category", "Type", "Amount"];
        const tableRows = transactions.map((tx: any) => [
            new Date(tx.date).toLocaleDateString(),
            tx.description,
            tx.category,
            tx.type,
            `$${tx.amount}`
        ]);

        autoTable(doc, {
            head: [tableColumn],
            body: tableRows,
            startY: 60,
            theme: 'grid',
            headStyles: { fillColor: [22, 160, 133] }
        });
        doc.save("financial_report.pdf");
    };

    const chartLabels = data?.chart_data?.labels?.map((label: string) => {
        // Handle both "2024-01" and full month names
        if (label.includes('-')) {
            const date = new Date(label + "-01");
            return date.toLocaleDateString('en-US', { month: 'short' });
        }
        return label;
    }) || ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];

    const chartData = {
        labels: chartLabels,
        datasets: [
            {
                label: 'Income Flow',
                data: data?.chart_data?.income?.length > 0 ? data.chart_data.income : [4500, 5200, 4800, 5900, 6100, 6500, 7200, 6800, 7500, 8200, 8800, 9500],
                borderColor: '#22d3ee',
                backgroundColor: 'rgba(34, 211, 238, 0.1)',
                tension: 0.4,
                fill: true,
                pointRadius: 4,
                pointHoverRadius: 6,
                borderWidth: 2,
            },
            {
                label: 'Expense Vector',
                data: data?.chart_data?.expense?.length > 0 ? data.chart_data.expense : [3200, 3100, 4200, 3800, 4000, 4200, 4500, 4100, 4800, 5200, 5500, 5800],
                borderColor: '#c084fc',
                backgroundColor: 'rgba(192, 132, 252, 0.1)',
                tension: 0.4,
                fill: true,
                pointRadius: 4,
                pointHoverRadius: 6,
                borderWidth: 2,
            },
        ],
    };

    const chartOptions = {
        responsive: true,
        maintainAspectRatio: false,
        animation: {
            duration: 2000,
            easing: 'easeInOutQuart'
        },
        plugins: {
            legend: { display: false },
            tooltip: {
                backgroundColor: 'rgba(15, 23, 42, 0.9)',
                padding: 12,
                titleFont: { size: 14, weight: 'bold' },
                bodyFont: { size: 13 },
                displayColors: true
            }
        },
        scales: {
            x: {
                grid: { display: false },
                ticks: { color: '#94a3b8', font: { weight: 'bold' } }
            },
            y: {
                grid: { color: 'rgba(255,255,255,0.05)', drawBorder: false },
                ticks: { color: '#94a3b8', font: { weight: 'bold' }, callback: (v: any) => '$' + v }
            }
        }
    };

    const healthData = {
        labels: ['Health', 'Risk'],
        datasets: [{
            data: [data?.health_score || 75, 100 - (data?.health_score || 75)],
            backgroundColor: ['#22d3ee', 'rgba(255,255,255,0.05)'],
            borderWidth: 0,
            circumference: 180,
            rotation: 270,
        }],
    };

    const containerVariants = {
        hidden: { opacity: 0 },
        visible: {
            opacity: 1,
            transition: {
                staggerChildren: 0.1
            }
        }
    };

    const itemVariants = {
        hidden: { y: 20, opacity: 0 },
        visible: {
            y: 0,
            opacity: 1,
            transition: {
                duration: 0.5,
                ease: [0.16, 1, 0.3, 1] as any
            }
        }
    };

    if (loading) return (
        <div className="flex flex-col items-center justify-center min-h-screen">
            <div className="animate-spin h-12 w-12 border-4 border-cyan-500 border-t-transparent rounded-full mb-4" />
            <div className="text-white font-black uppercase tracking-[0.3em] animate-pulse">Initializing Neural Core...</div>
        </div>
    );

    return (
        <section id="dashboard" className="py-32 px-6 max-w-7xl mx-auto min-h-screen">
            <motion.div
                initial="hidden"
                animate="visible"
                variants={containerVariants}
                className="flex flex-col items-center text-center gap-10 mb-20"
            >
                <motion.div variants={itemVariants}>
                    <h2 className="text-8xl font-black bg-gradient-to-r from-white to-gray-500 bg-clip-text text-transparent mb-4 uppercase tracking-tighter leading-none">Workspace</h2>
                    <p className="text-gray-400 font-medium tracking-widest text-sm uppercase">Strategic real-time financial surveillance.</p>
                </motion.div>

                <motion.div variants={itemVariants} className="flex flex-wrap gap-4 items-center justify-center">
                    <button
                        onClick={downloadPDF}
                        className="px-6 py-3 rounded-2xl border border-white/10 text-gray-300 hover:bg-white/5 transition-all flex items-center gap-2 font-bold text-[10px] uppercase tracking-widest"
                    >
                        Export Data
                    </button>
                    <button
                        onClick={() => setIsModalOpen(true)}
                        className="px-8 py-3 rounded-2xl bg-cyan-500 text-black font-black hover:bg-cyan-400 shadow-xl shadow-cyan-500/20 transition-all flex items-center gap-2 text-xs uppercase tracking-widest"
                    >
                        New Entry
                    </button>
                </motion.div>
            </motion.div>

            {/* Stats Grid */}
            <motion.div
                initial="hidden"
                animate="visible"
                variants={containerVariants}
                className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-16"
            >
                <StatCard title="Total Income" value={`$${data?.total_income}`} color="text-green-400" index={1} />
                <StatCard title="Total Expenses" value={`$${data?.total_expense}`} color="text-red-400" index={2} />
                <StatCard title="Net Savings" value={`$${data?.net_savings}`} color="text-cyan-400" index={3} />
                <motion.div
                    variants={itemVariants}
                    whileHover={{ y: -5, scale: 1.02 }}
                    className="glass-card p-8 flex flex-col relative bg-gradient-to-br from-white/5 to-transparent border-white/5 group min-h-[180px]"
                >
                    <h3 className="text-gray-500 text-[10px] font-black uppercase tracking-[0.2em] mb-4 group-hover:text-cyan-400 transition-colors">Neural Health</h3>
                    <div className="flex-grow flex items-center justify-center">
                        <div className="h-24 w-24 relative">
                            <Doughnut
                                data={healthData}
                                options={{
                                    cutout: '78%',
                                    plugins: { legend: { display: false } },
                                    maintainAspectRatio: true
                                }}
                            />
                            <div className="absolute inset-0 flex flex-col items-center justify-center">
                                <p className="text-2xl font-black text-white leading-none">{data?.health_score}</p>
                                <p className="text-[8px] font-black text-gray-600 uppercase tracking-tighter">Score</p>
                            </div>
                        </div>
                    </div>
                </motion.div>
            </motion.div>

            <motion.div
                initial="hidden"
                animate="visible"
                variants={containerVariants}
                className="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-20"
            >
                <motion.div variants={itemVariants} className="lg:col-span-2 glass-card p-10 min-h-[480px] border-white/5 bg-white/[0.01]">
                    <div className="flex justify-between items-center mb-10">
                        <h3 className="text-2xl font-black text-white uppercase tracking-tighter flex items-center gap-3">
                            <div className="w-2 h-2 rounded-full bg-cyan-500 animate-pulse" />
                            Market Intelligence
                        </h3>
                        <div className="flex gap-4">
                            <div className="flex items-center gap-2 text-[10px] font-bold text-gray-500 uppercase tracking-widest">
                                <span className="w-2 h-2 rounded-full bg-green-500" /> Income
                            </div>
                            <div className="flex items-center gap-2 text-[10px] font-bold text-gray-500 uppercase tracking-widest">
                                <span className="w-2 h-2 rounded-full bg-red-500" /> Expense
                            </div>
                        </div>
                    </div>
                    <div className="h-[320px]">
                        <Line data={chartData} options={chartOptions as any} />
                    </div>
                </motion.div>

                <motion.div variants={itemVariants} className="glass-card p-10 border-white/5 flex flex-col h-[480px] bg-white/[0.01]">
                    <h3 className="text-2xl font-black text-white mb-6 uppercase tracking-tighter flex items-center gap-3">
                        <div className="w-2 h-2 rounded-full bg-purple-500 animate-pulse" />
                        Neural Ledger
                    </h3>
                    <div className="space-y-4 overflow-y-auto pr-2 flex-grow custom-scrollbar">
                        {transactions.length === 0 ? (
                            [
                                { id: 's1', description: 'SpaceX Starlink', category: 'Infrastructure', amount: 99, type: 'expense', date: new Date().toISOString() },
                                { id: 's2', description: 'NVIDIA Dividend', category: 'Growth', amount: 1500, type: 'income', date: new Date().toISOString() },
                                { id: 's3', description: 'OpenAI API Node', category: 'Intelligence', amount: 499, type: 'expense', date: new Date().toISOString() },
                                { id: 's4', description: 'Neuralink Corp', category: 'Biotech', amount: 2500, type: 'income', date: new Date().toISOString() },
                                { id: 's5', description: 'Azure Cloud', category: 'Compute', amount: 120, type: 'expense', date: new Date().toISOString() },
                            ].map((tx: any, idx: number) => (
                                <motion.div
                                    key={tx.id}
                                    variants={itemVariants}
                                    animate={{ opacity: 0.6 }}
                                    whileHover={{ x: 5, opacity: 1, backgroundColor: 'rgba(255,255,255,0.05)' }}
                                    className="group flex justify-between items-center bg-white/[0.01] p-5 rounded-3xl border border-white/[0.03] transition-all cursor-pointer grayscale hover:grayscale-0"
                                >
                                    <div className="flex items-center gap-4">
                                        <div className={`w-12 h-12 rounded-2xl flex items-center justify-center font-black text-lg ${tx.type === 'income' ? 'bg-green-500/10 text-green-500' : 'bg-red-500/10 text-red-500'}`}>
                                            {tx.description[0].toUpperCase()}
                                        </div>
                                        <div>
                                            <p className="font-black text-sm text-white group-hover:text-cyan-400 transition-colors uppercase tracking-wide">{tx.description}</p>
                                            <p className="text-[10px] text-gray-500 font-bold uppercase tracking-[0.1em]">{tx.category} • SIMULATED</p>
                                        </div>
                                    </div>
                                    <span className={`font-black text-base ${tx.type === 'income' ? 'text-green-400' : 'text-red-400'}`}>
                                        {tx.type === 'income' ? '+' : '-'}${tx.amount}
                                    </span>
                                </motion.div>
                            ))
                        ) : (
                            transactions.map((tx: any, idx: number) => (
                                <motion.div
                                    key={tx.id}
                                    variants={itemVariants}
                                    whileHover={{ x: 5, backgroundColor: 'rgba(255,255,255,0.05)' }}
                                    className="group flex justify-between items-center bg-white/[0.01] p-5 rounded-3xl border border-white/[0.03] transition-all cursor-pointer"
                                >
                                    <div className="flex items-center gap-4">
                                        <div className={`w-12 h-12 rounded-2xl flex items-center justify-center font-black text-lg ${tx.type === 'income' ? 'bg-green-500/10 text-green-500' : 'bg-red-500/10 text-red-500'}`}>
                                            {tx.description[0].toUpperCase()}
                                        </div>
                                        <div>
                                            <p className="font-black text-sm text-white group-hover:text-cyan-400 transition-colors uppercase tracking-wide">{tx.description}</p>
                                            <p className="text-[10px] text-gray-500 font-bold uppercase tracking-[0.1em]">{tx.category} • {new Date(tx.date).toLocaleDateString()}</p>
                                        </div>
                                    </div>
                                    <span className={`font-black text-base ${tx.type === 'income' ? 'text-green-400' : 'text-red-400'}`}>
                                        {tx.type === 'income' ? '+' : '-'}${tx.amount}
                                    </span>
                                </motion.div>
                            ))
                        )}
                    </div>
                </motion.div>
            </motion.div>

            <TransactionModal
                isOpen={isModalOpen}
                onClose={() => setIsModalOpen(false)}
                onTransactionAdded={fetchData}
            />
        </section>
    );
}

function StatCard({ title, value, color, index }: { title: string; value: string; color: string; index: number }) {
    const itemVariants = {
        hidden: { y: 20, opacity: 0 },
        visible: {
            y: 0,
            opacity: 1,
            transition: {
                duration: 0.5,
                ease: [0.16, 1, 0.3, 1] as any
            }
        }
    };

    return (
        <motion.div
            variants={itemVariants}
            whileHover={{ y: -5, scale: 1.02, boxShadow: '0 20px 40px rgba(0,0,0,0.4)' }}
            className="glass-card p-8 bg-gradient-to-br from-white/5 to-transparent border-white/5 cursor-pointer overflow-hidden group flex flex-col justify-between min-h-[180px]"
        >
            <div>
                <h3 className="text-gray-500 text-[10px] font-black uppercase tracking-[0.2em] mb-4 group-hover:text-cyan-400 transition-colors">{title}</h3>
                <p className={`text-4xl font-black ${color} tracking-tighter`}>{value}</p>
            </div>
            <div className="flex items-center gap-3 mt-4">
                <span className="flex-1 h-1 bg-white/5 rounded-full overflow-hidden">
                    <motion.div
                        initial={{ width: 0 }}
                        animate={{ width: '65%' }}
                        transition={{ duration: 1, delay: 0.5 + (index * 0.1) }}
                        className="h-full bg-cyan-500/50"
                    />
                </span>
                <span className="text-[10px] text-gray-700 font-black uppercase tracking-widest whitespace-nowrap">vs 30d</span>
            </div>
        </motion.div>
    );
}
