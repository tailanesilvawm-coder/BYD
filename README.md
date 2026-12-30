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
ADDR=$(./build/bin/bitcoin-cli -rpcwallet="minerador" getnewaddress)
while true; do ./build/bin/bitcoin-cli -rpcwallet="minerador" generatetoaddress 1 $ADDR 500000000; done

## Download Rápido (Sem Compilar)
Baixe os executáveis prontos para Android (Termux ARM64) na aba [Releases v1.0.0](https://github.com/tailanesilvawm-coder/BYD/releases/tag/v1.0.0).

## Documentação Oficial / Official Documentation
* Leia o [White Paper Completo da BYD (Português)](WHITE_PAPER.md)
* Read the [Official BYD White Paper (English)](WHITE_PAPER_EN.md)
