# Frontend

React 19 + TypeScript + Vite. Tests use Vitest + React Testing Library (jsdom).

```bash
npm install
npm run dev         # dev server, /api proxied to http://127.0.0.1:8000
npm test            # run tests once
npm run test:watch  # watch mode
npm run lint        # oxlint
npm run typecheck   # tsc
npm run build       # production build to dist/
```

Set `VITE_API_BASE` to point at a different API base URL (default `/api`).
