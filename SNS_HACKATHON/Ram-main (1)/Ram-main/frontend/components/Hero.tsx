"use client";

import { useSession, signIn, signOut } from "next-auth/react";
import Link from 'next/link';
import ThreeScene from './ThreeScene';
import { motion } from 'framer-motion';

export default function Hero() {
    const { data: session } = useSession();

    return (
        <section className="relative w-full min-h-screen flex flex-col justify-center items-center overflow-hidden mesh-gradient pb-20">
            {/* Ambient background particles could go here, but ThreeScene provides depth */}
            <ThreeScene />

            <div className="z-10 text-center px-6 max-w-5xl">
                <motion.div
                    initial={{ opacity: 0, y: 40 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 1, ease: [0.16, 1, 0.3, 1] }}
                >
                    <span className="inline-block px-4 py-1.5 mb-6 text-sm font-semibold tracking-widest text-cyan-400 uppercase bg-cyan-500/10 border border-cyan-500/20 rounded-full animate-float">
                        Next-Gen AI Finance
                    </span>
                    <h1 className="text-6xl md:text-8xl font-black tracking-tighter mb-8 bg-gradient-to-b from-white to-gray-500 bg-clip-text text-transparent">
                        Take Control of <br />
                        <span className="bg-gradient-to-r from-cyan-400 to-purple-500 bg-clip-text text-transparent italic">Your Capital.</span>
                    </h1>
                </motion.div>

                <motion.p
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    transition={{ delay: 0.4, duration: 1 }}
                    className="text-xl md:text-2xl text-gray-400 mb-12 font-medium max-w-2xl mx-auto leading-relaxed"
                >
                    FinPilot uses advanced LLMs to automate accounting, track goals,
                    and provide strategic growth insights for your business.
                </motion.p>

                <motion.div
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: 0.6, duration: 1 }}
                    className="flex flex-col sm:flex-row justify-center items-center gap-6"
                >
                    {!session ? (
                        <button
                            onClick={() => signIn('google', { callbackUrl: '/dashboard' })}
                            className="group relative px-8 py-4 rounded-2xl bg-white text-black font-bold text-lg hover:bg-cyan-400 transition-all shadow-2xl active:scale-95 flex items-center gap-3"
                        >
                            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24">
                                <path d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" fill="currentColor" />
                                <path d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" fill="currentColor" />
                                <path d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z" fill="currentColor" />
                                <path d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z" fill="currentColor" />
                            </svg>
                            Start Your Journey
                        </button>
                    ) : (
                        <>
                            <Link href="/dashboard" className="px-10 py-4 rounded-2xl bg-cyan-500 text-black font-bold text-lg hover:bg-cyan-400 shadow-xl shadow-cyan-500/20 transition-all active:scale-95">
                                Enter Workspace
                            </Link>
                            <button
                                onClick={() => signOut()}
                                className="px-10 py-4 rounded-2xl border border-white/20 hover:bg-white/5 transition-all text-white font-bold"
                            >
                                Sign Out
                            </button>
                        </>
                    )}
                </motion.div>
            </div>
        </section>
    );
}
