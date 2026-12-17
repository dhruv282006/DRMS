# DRMS frontend

React 19 and Vite dashboard using Leaflet, Recharts, Zustand, and Tailwind CSS.

Follow the [project setup guide](../../README.md) to install dependencies and start both the backend and frontend on another device.

From this directory:

```sh
npm ci
npm run dev
```

On Windows PowerShell, use `npm.cmd` if `npm.ps1` is blocked by script policy.

The dashboard runs at <http://localhost:5173>. Its Vite development server proxies `/api` to `http://127.0.0.1:8000`, so the FastAPI backend must also be running.

`npm run build` generates `dist/`. Production hosting requires an API reverse proxy and React Router fallback; see the deployment note in the project README.
