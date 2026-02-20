"use client";

import { useSession } from "next-auth/react";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
import NavBar from "../../components/NavBar";
import TransactionForm from "../../components/TransactionForm";

export default function AddTransactionPage() {
    const { data: session, status } = useSession();
    const router = useRouter();

    useEffect(() => {
        if (status === "unauthenticated") {
            router.push("/");
        }
    }, [status, router]);

    if (status === "loading") return <div className="text-center p-20 text-white">Loading...</div>;

    return (
        <main className="min-h-screen bg-transparent pt-24 px-6 max-w-4xl mx-auto">
            <NavBar />
            <h1 className="text-4xl font-bold mb-8 text-center bg-gradient-to-r from-cyan-400 to-purple-500 bg-clip-text text-transparent">Add New Transaction</h1>

            <div className="glass-card p-8 neon-text-subtle">
                <TransactionForm onTransactionAdded={() => {
                    alert("Transaction Added!");
                    router.push('/dashboard');
                }} />
            </div>
        </main>
    );
}
