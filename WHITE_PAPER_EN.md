# Official White Paper — BYD Core (BYD)

**Version:** 1.0  
**Date:** December 2026  
**Official Repository:** https://https://github.comtailanesilvawm-coder/BYD  

---

## 1. Executive Summary
**BYD Core (BYD)** is a decentralized, open-source, peer-to-peer cryptocurrency built on the proven Bitcoin Core architecture. Its goal is to enable fast, secure, and intermediary-free digital transactions, with a fair and transparent issuance conducted exclusively through Proof-of-Work mining.

## 2. Technical Specifications (Tokenomics)
* **Coin Name:** BYD Core
* **Symbol / Ticker:** BYD
* **Maximum Total Supply:** 60,000,000 BYD (60 million units)
* **Consensus Algorithm:** Proof-of-Work (SHA-256)
* **Initial Block Reward:** 120 BYD
* **Address Prefix (Bech32):** `byd1...`
* **Default P2P Network Port:** `19555`
* **Premine:** 0% (100% open mining distribution)

## 3. Monetary Policy and Issuance
Unlike fiat currencies subject to unlimited inflation, BYD's supply is mathematically capped at **60,000,000 units** in the source code (`MAX_MONEY`). New blocks are validated by network miners and initially rewarded with **120 BYD** per block, following scheduled halvings to ensure progressive scarcity over time.

## 4. Security and Decentralization
Every transaction on the BYD network is cryptographically signed and recorded on an immutable public ledger (blockchain). Anyone in the world can download the source code, audit the consensus rules, operate a Full Node, and participate in mining using compatible computers or mobile devices.

## 5. How to Join and Mine
1. **Download and compile the official node:**
   `git clone https://https://github.comtailanesilvawm-coder/BYD.git`
2. **Connect to the network seed node:**
   `./build/bin/bitcoind -daemon -addnode=substrate-legally.tun.ply.gg:25565`
3. **Create a wallet and mine blocks:**
   `./build/bin/bitcoin-cli createwallet "miner"`
   `./build/bin/bitcoin-cli -rpcwallet=miner -generate 1`
