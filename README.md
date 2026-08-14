# GovTenderChain
GovTenderChain
# GovTenderChain

Blockchain-based sealed-bid public tendering system with agentic collusion detection.

Submitted for: Hackers Occupied Pune — Phase 1  
Track: Web3 & Blockchain / Agentic AI

---

## Problem

India's public procurement sector processes transactions worth ₹40–50 lakh crore 
annually. Two critical failure modes undermine its integrity:

1. **Bid leakage** — confidential bid amounts are accessible to portal operators 
   before the opening window, enabling insider tip-offs to favoured contractors.
2. **Cartel rotation** — groups of companies coordinate to take turns winning 
   tenders while keeping prices artificially high.

Existing portals like CPPP and GeM digitised paperwork but rely on policy-based 
trust. The platform operator can technically read every sealed bid.

---

## Solution

GovTenderChain addresses both failure modes:

- **Cryptographic commit-reveal bidding** on Polygon blockchain — bids are 
  submitted as keccak256 hashes. Nobody, including the platform operator, can 
  read a bid before the reveal window closes.
- **Agentic collusion screener** — an AI agent runs six statistical screens 
  across tender history and delivers an explained anomaly report to a human auditor. 
  The agent never auto-disqualifies — enforcement is always human-in-the-loop.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Smart Contracts | Solidity 0.8.20 + Hardhat |
| Blockchain | Polygon Amoy Testnet |
| Frontend | Next.js + TypeScript + ethers.js |
| Wallet | MetaMask |
| Backend | Node.js + Express |
| Database | PostgreSQL (Supabase) |
| File Storage | IPFS (Web3.storage) |
| AI Agent | Python + LangChain + Groq LLaMA 3 |
| Containerisation | Docker |

---

## Quick Start

```bash
git clone https://github.com/[yourname]/GovTenderChain
cd GovTenderChain
cp .env.example .env
# Fill in your environment variables
npm install
npx hardhat compile
npx hardhat test
```

See full installation guide in project documentation Section 7.

---

## License

MIT License — see LICENSE file.
