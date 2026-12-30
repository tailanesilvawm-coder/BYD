# White Paper Oficial — BYD Core (BYD)

**Versão:** 1.0  
**Data:** Dezembro de 2026  
**Repositório Oficial:** https://https://github.comtailanesilvawm-coder/BYD  

---

## 1. Resumo Executivo
A **BYD Core (BYD)** é uma criptomoeda descentralizada, de código aberto e ponto a ponto (peer-to-peer), desenvolvida sobre a arquitetura comprovada do Bitcoin Core. Seu objetivo é permitir transações digitais rápidas, seguras e sem intermediários, com emissão justa e transparente realizada exclusivamente por meio de mineração por Prova de Trabalho (Proof-of-Work).

## 2. Especificações Técnicas (Tokenomics)
* **Nome da Moeda:** BYD Core
* **Símbolo / Ticker:** BYD
* **Suprimento Máximo Total:** 60.000.000 BYD (60 milhões de unidades)
* **Algoritmo de Consenso:** Proof-of-Work (SHA-256)
* **Recompensa Inicial por Bloco:** 120 BYD
* **Prefixo de Endereço (Bech32):** `byd1...`
* **Porta P2P Padrão da Rede:** `19555`
* **Pré-mineração (Premine):** 0% (distribuição 100% via mineração aberta)

## 3. Política Monetária e Emissão
Diferente de moedas fiduciárias sujeitas à inflação ilimitada, o fornecimento da BYD é matematicamente limitado a **60.000.000 de unidades** no código-fonte (`MAX_MONEY`). Novos blocos são validados pelos mineradores da rede e recompensados inicialmente com **120 BYD** por bloco, seguindo reduções programadas (halving) para garantir escassez progressiva ao longo do tempo.

## 4. Segurança e Descentralização
Cada transação na rede BYD é assinada criptograficamente e registrada em um livro-razão público imutável (blockchain). Qualquer pessoa no mundo pode baixar o código-fonte, auditar as regras de consenso, operar um nó completo (Full Node) e participar da mineração usando computadores ou dispositivos compatíveis.

## 5. Como Participar e Minerar
1. **Baixar e compilar o nó oficial:**
   `git clone https://https://github.comtailanesilvawm-coder/BYD.git`
2. **Conectar-se ao nó semente da rede:**
   `./build/bin/bitcoind -daemon -addnode=substrate-legally.tun.ply.gg:25565`
3. **Gerar carteira e minerar blocos:**
   `./build/bin/bitcoin-cli createwallet "minerador"`
   `./build/bin/bitcoin-cli -rpcwallet=minerador -generate 1`
