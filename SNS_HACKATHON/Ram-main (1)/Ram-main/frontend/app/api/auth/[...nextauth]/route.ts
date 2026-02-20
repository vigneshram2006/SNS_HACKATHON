import NextAuth from "next-auth"
import GoogleProvider from "next-auth/providers/google"

const handler = NextAuth({
    providers: [
        GoogleProvider({
            clientId: process.env.GOOGLE_CLIENT_ID || "",
            clientSecret: process.env.GOOGLE_CLIENT_SECRET || "",
        }),
    ],
    callbacks: {
        async session({ session, token, user }) {
            // Here you can add logic to save the user to your backend if needed
            // For now we just return the session
            return session
        }
    },
    pages: {
        signIn: '/dashboard', // Redirect to dashboard after login logic (though next-auth auto-redirects to callbackUrl usually)
    }
})

export { handler as GET, handler as POST }
