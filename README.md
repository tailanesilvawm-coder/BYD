# BYD-core

## Como conectar e minerar a BYD

1. Baixar e compilar:
git clone https://github.com/tailanesilvawm-coder/BYD.git
cd BYD
cmake -B build && cmake --build build -j$(nproc)

2. Conectar à rede BYD:
./build/bin/bitcoind -daemon -addnode=substrate-legally.tun.ply.gg:25565

3. Criar carteira e minerar blocos:
./build/bin/bitcoin-cli createwallet "minerador"
./build/bin/bitcoin-cli -rpcwallet=minerador -generate 1

## Documentação Oficial
Leia o [White Paper Completo da BYD](WHITE_PAPER.md) com todas as regras e especificações da rede.

## Download Rápido (Sem Compilar)
Baixe os arquivos prontos para Android (Termux ARM64) na aba [Releases v1.0.0](https://github.com/tailanesilvawm-coder/BYD/releases/tag/v1.0.0).
