# BYD-core

## Como conectar e minerar a BYD

1. Baixar e compilar:
git clone https://github.com/tailanesilvawm-coder/BYD.git
cd BYD
cmake -B build && cmake --build build -j$(nproc)

2. Conectar à rede BYD:
./build/bin/bitcoind -daemon -addnode=COLE_AQUI_O_ENDERECO_DO_PLAYIT

3. Criar carteira e minerar blocos:
./build/bin/bitcoin-cli createwallet "minerador"
./build/bin/bitcoin-cli -rpcwallet=minerador -generate 1
