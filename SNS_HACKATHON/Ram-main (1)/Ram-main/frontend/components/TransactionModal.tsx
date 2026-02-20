"use client";

import { motion, AnimatePresence } from "framer-motion";
import TransactionForm from "./TransactionForm";

interface TransactionModalProps {
    isOpen: boolean;
    onClose: () => void;
    onTransactionAdded: () => void;
}

export default function TransactionModal({ isOpen, onClose, onTransactionAdded }: TransactionModalProps) {
    const handleSuccess = () => {
        onTransactionAdded();
        // Close modal after a short delay to show success message inside form, or immediately?
        // Let's close it after 1.5 seconds to let the user see "Success"
        setTimeout(() => {
            onClose();
        }, 1500);
    };

    return (
        <AnimatePresence>
            {isOpen && (
                <>
                    {/* Backdrop */}
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        exit={{ opacity: 0 }}
                        onClick={onClose}
                        className="fixed inset-0 z-[100] bg-black/60 backdrop-blur-sm flex items-center justify-center"
                    >
                        {/* Modal Content */}
                        <motion.div
                            initial={{ scale: 0.9, opacity: 0, y: 20 }}
                            animate={{ scale: 1, opacity: 1, y: 0 }}
                            exit={{ scale: 0.9, opacity: 0, y: 20 }}
                            onClick={(e) => e.stopPropagation()} // Prevent closing when clicking inside
                            className="relative w-full max-w-md mx-4"
                        >
                            <button
                                onClick={onClose}
                                className="absolute top-4 right-4 z-10 text-gray-400 hover:text-white transition-colors"
                            >
                                <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                                </svg>
                            </button>

                            {/* We reuse TransactionForm but customize container styles via global css or just let it be card */}
                            <div className="bg-[#0f1014] border border-cyan-500/30 rounded-2xl shadow-2xl shadow-cyan-500/10 overflow-hidden">
                                <TransactionForm onTransactionAdded={handleSuccess} />
                            </div>
                        </motion.div>
                    </motion.div>
                </>
            )}
        </AnimatePresence>
    );
}
