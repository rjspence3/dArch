# dArch

Reconstructs architectural decision timelines from public GitHub history.

**[Live demo →](https://darch-ui.vercel.app)**

## What it does

- Surfaces architectural **decisions** and **anti-decisions** extracted from PR discussions and reverts
- Classifies constraints by type (state validity, determinism, serialization, etc.)
- Lets you browse a decision timeline for any analyzed repository

## Tech stack

- **Next.js 16** (App Router) · **React 19** · **TypeScript** · **Tailwind CSS 4**
- Deployed on **Vercel**

## Running locally

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## License

MIT
