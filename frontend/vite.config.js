import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// Configuração do Vite: só o plugin do React e a porta fixa 5173,
// que é a origem liberada no CORS do back-end.
export default defineConfig({
  plugins: [react()],
  server: { port: 5173, strictPort: true },
});
