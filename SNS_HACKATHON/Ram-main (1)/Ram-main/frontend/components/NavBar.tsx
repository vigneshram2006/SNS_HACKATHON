"use client";

import Link from 'next/link';
import { useSession, signIn, signOut } from "next-auth/react";
import { motion } from "framer-motion";

export default function NavBar() {
    const { data: session } = useSession();

    return (
        <motion.nav
            initial={{ y: -100, x: '-50%', opacity: 0 }}
            animate={{ y: 0, x: '-50%', opacity: 1 }}
            transition={{ type: 'spring', damping: 20, stiffness: 100, delay: 0.2 }}
            className="fixed top-8 left-1/2 z-[100] w-auto"
        >
            <div className="glass-card px-6 py-2 flex items-center gap-8 bg-white/5 backdrop-blur-xl border-white/10 shadow-2xl rounded-3xl">
                {/* Logo Section */}
                <Link href="/" className="flex items-center space-x-3 group cursor-pointer shrink-0">
                    <motion.div
                        whileHover={{ rotate: 180, scale: 1.1 }}
                        transition={{ duration: 0.5, ease: "anticipate" }}
                        className="w-8 h-8 bg-gradient-to-tr from-cyan-500 to-purple-600 rounded-lg flex items-center justify-center shadow-lg shadow-cyan-500/20"
                    >
                        <span className="text-white font-black text-xl">F</span>
                    </motion.div>
                    <span className="text-lg font-black bg-gradient-to-r from-white to-gray-500 bg-clip-text text-transparent group-hover:from-cyan-400 group-hover:to-purple-500 transition-all uppercase tracking-tighter">
                        FinPilot
                    </span>
                </Link>

                {/* Center Section - Navigation Links */}
                <div className="hidden lg:flex items-center bg-white/[0.03] p-1 rounded-2xl border border-white/5 shrink-0">
                    {session && (
                        <div className="flex items-center">
                            <NavLink href="/dashboard">Workspace</NavLink>
                            <NavLink href="/transactions">Ledger</NavLink>
                            <NavLink href="/ai-reports">Intelligence</NavLink>
                            <NavLink href="/budget">Policy</NavLink>
                            <NavLink href="/goals">Targets</NavLink>
                        </div>
                    )}
                </div>

                {/* Right Section - User Profile */}
                <div className="flex items-center space-x-4 shrink-0">
                    {session ? (
                        <div className="flex items-center gap-4 pl-4 border-l border-white/10">
                            <Link href="/settings" className="flex items-center gap-4 group cursor-pointer">
                                <div className="text-center hidden sm:flex flex-col justify-center">
                                    <p className="text-[8px] text-gray-500 font-black uppercase tracking-widest leading-none mb-1 opacity-50">Authenticated</p>
                                    <p className="text-[10px] font-black text-white group-hover:text-cyan-400 transition-colors uppercase tracking-tight leading-none">{session.user?.name}</p>
                                </div>
                                {session.user?.image && (
                                    <motion.img
                                        whileHover={{ scale: 1.1, rotate: 5 }}
                                        src={session.user.image}
                                        alt={session.user.name || "User"}
                                        className="w-8 h-8 rounded-lg border border-cyan-500/30 shadow-lg shadow-cyan-500/10"
                                    />
                                )}
                            </Link>
                            <button
                                onClick={() => signOut()}
                                className="px-3 py-1.5 rounded-lg bg-white/5 text-[8px] font-black uppercase tracking-widest text-gray-400 hover:bg-red-500/10 hover:text-red-400 transition-all border border-white/5"
                            >
                                Terminate
                            </button>
                        </div>
                    ) : (
                        <motion.button
                            whileHover={{ scale: 1.05 }}
                            whileTap={{ scale: 0.95 }}
                            onClick={() => signIn('google', { callbackUrl: '/dashboard' })}
                            className="px-6 py-2 rounded-lg bg-white text-black hover:bg-cyan-400 transition-all text-[10px] font-black uppercase tracking-widest shadow-xl shadow-white/5"
                        >
                            Open Access
                        </motion.button>
                    )}
                </div>
            </div>
        </motion.nav>
    );
}

function NavLink({ href, children }: { href: string; children: React.ReactNode }) {
    return (
        <Link
            href={href}
            className="px-5 py-2.5 rounded-xl text-[10px] font-black uppercase tracking-[0.2em] text-gray-500 hover:text-white hover:bg-white/5 transition-all"
        >
            {children}
        </Link>
    );
}
