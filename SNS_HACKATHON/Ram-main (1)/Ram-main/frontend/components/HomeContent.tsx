"use client";

import { useSession, signIn, signOut } from "next-auth/react";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
import NavBar from "../components/NavBar";
import Hero from "../components/Hero";
import { motion } from "framer-motion";

export default function HomeContent() {
    const { data: session, status } = useSession();
    const router = useRouter();

    useEffect(() => {
        if (status === "authenticated") {
            router.push("/dashboard");
        }
    }, [status, router]);

    if (status === "loading") {
        return (
            <div className="flex h-screen w-full flex-col items-center justify-center mesh-gradient">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-cyan-500 mb-4"></div>
                <div className="text-cyan-500 font-black tracking-widest animate-pulse uppercase text-[10px]">Synchronizing...</div>
            </div>
        );
    }

    if (session) {
        return (
            <div className="flex h-screen w-full flex-col items-center justify-center mesh-gradient">
                <div className="text-cyan-500 font-black tracking-widest animate-pulse uppercase text-[10px]">Access Granted... Redirecting...</div>
            </div>
        );
    }

    // If not logged in, show Hero/Login Page
    return (
        <main className="min-h-screen bg-transparent relative overflow-hidden">
            {/* We can reuse Hero logic here, but with a Login action */}
            <Hero />
        </main>
    );
}
