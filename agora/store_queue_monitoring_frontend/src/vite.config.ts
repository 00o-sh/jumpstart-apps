import { defineConfig } from "vitest/config";
import { loadEnv } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig(({ mode }) => {
    // BACKEND_API_URL and AI_API_URL say where the development server finds the two APIs.
    // In production nginx.conf.template does this instead.
    const env = loadEnv(mode, ".", "");
    return {
        plugins: [react()],
        envPrefix: "REACT_APP_",
        build: { outDir: "build" },
        // Bootstrap 5 still uses Sass features that are on their way out.
        css: { preprocessorOptions: { scss: { quietDeps: true, silenceDeprecations: ["import"] } } },
        server: {
            port: 3000,
            proxy: {
                ...(env.BACKEND_API_URL && { "/api": { target: env.BACKEND_API_URL, secure: false } }),
                ...(env.AI_API_URL && {
                    "/ai": {
                        target: env.AI_API_URL,
                        secure: false,
                        rewrite: (path: string) => path.replace(/^\/ai/, ""),
                    },
                }),
            },
        },
        test: { environment: "jsdom", setupFiles: "./src/test-setup.ts" },
    };
});
