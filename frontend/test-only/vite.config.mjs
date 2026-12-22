import {defineConfig} from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import {fileURLToPath} from 'node:url'
const stub=fileURLToPath(new URL('./firebase.ts',import.meta.url))
export default defineConfig({plugins:[react(),tailwindcss(),{name:'explicit-browser-test-mock',enforce:'pre',resolveId(id){if(id==='./firebase'||id==='firebase/auth')return stub}}],server:{host:'127.0.0.1',port:5273,strictPort:true,proxy:{'/api':{target:'http://127.0.0.1:8100',changeOrigin:true}}}})
