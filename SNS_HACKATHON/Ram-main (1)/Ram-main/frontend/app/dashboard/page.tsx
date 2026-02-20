"use client";

import { useSession } from "next-auth/react";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
import Dashboard from "../../components/Dashboard";
import NavBar from "../../components/NavBar";

export default function DashboardPage() {
    const { data: session, status } = useSession();
    const router = useRouter();

    useEffect(() => {
        if (status === "unauthenticated") {
            router.push("/");
        }
    }, [status, router]);

    if (status === "loading") return <div className="text-center p-20">Loading...</div>;

    if (!session) return null;

    return (
        <main className="min-h-screen mesh-gradient text-white">
            <Dashboard />
        </main>
    );
}
