with open("src/consensus/amount.h", "r") as f:
    c = f.read()
c = c.replace("inline constexpr CAmount MAX_MONEY{21'000'000 * COIN};", "inline constexpr CAmount MAX_MONEY{60'000'000 * COIN};")
with open("src/consensus/amount.h", "w") as f:
    f.write(c)

with open("src/validation.cpp", "r") as f:
    v = f.read()
old_sub = """CAmount GetBlockSubsidy(int nHeight, const Consensus::Params& consensusParams)
{
    int halvings = nHeight / consensusParams.nSubsidyHalvingInterval;
    // Force block reward to zero when right shift is undefined.
    if (halvings >= 64)
        return 0;

    CAmount nSubsidy = 50 * COIN;
    // Subsidy is cut in half every 210,000 blocks which will occur approximately every 4 years.
    nSubsidy >>= halvings;
    return nSubsidy;
}"""
new_sub = """CAmount GetBlockSubsidy(int nHeight, const Consensus::Params& consensusParams)
{
    if (nHeight >= 500000)
        return 0;
    return 120 * COIN;
}"""
assert old_sub in v, "Erro ao localizar GetBlockSubsidy"
v = v.replace(old_sub, new_sub)
with open("src/validation.cpp", "w") as f:
    f.write(v)

with open("src/kernel/chainparams.cpp", "r") as f:
    p = f.read()

p = p.replace(
    'const char* pszTimestamp = "The Times 03/Jan/2009 Chancellor on brink of second bailout for banks";',
    'const char* pszTimestamp = "BYD Coin Genesis Block - 28/Dec/2026";'
)

replacements = [
    ("consensus.nSubsidyHalvingInterval = 210000;", "consensus.nSubsidyHalvingInterval = 500000;"),
    ("consensus.BIP34Height = 227931;", "consensus.BIP34Height = 1;"),
    ('consensus.BIP34Hash = uint256{"000000000000024b89b42a942fe0d9fea3bb44ab7bd1b19115dd6a759c0808b8"};', 'consensus.BIP34Hash = uint256{};'),
    ("consensus.BIP65Height = 388381;", "consensus.BIP65Height = 1;"),
    ("consensus.BIP66Height = 363725;", "consensus.BIP66Height = 1;"),
    ("consensus.CSVHeight = 419328;", "consensus.CSVHeight = 1;"),
    ("consensus.SegwitHeight = 481824;", "consensus.SegwitHeight = 1;"),
    ('consensus.powLimit = uint256{"00000000ffffffffffffffffffffffffffffffffffffffffffffffffffffffff"};', 'consensus.powLimit = uint256{"00000fffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"};'),
    ("consensus.nPowTargetTimespan = 14 * 24 * 60 * 60;", "consensus.nPowTargetTimespan = 60 * 60;"),
    ("consensus.nPowTargetSpacing = 10 * 60;", "consensus.nPowTargetSpacing = 63;"),
    ('consensus.nMinimumChainWork = uint256{"000000000000000000000000000000000000000145ec036acc5ba740052af1a0"};', 'consensus.nMinimumChainWork = uint256{"0000000000000000000000000000000000000000000000000000000000100010"};'),
    ('consensus.defaultAssumeValid = uint256{"00000000000000000000748969ec33043c0e52a763c6dd5193861f559f2c72e3"};', 'consensus.defaultAssumeValid = uint256{};'),
    ("pchMessageStart[0] = 0xf9;", "pchMessageStart[0] = 0xb2;"),
    ("pchMessageStart[1] = 0xbe;", "pchMessageStart[1] = 0xd9;"),
    ("pchMessageStart[2] = 0xb4;", "pchMessageStart[2] = 0xe1;"),
    ("pchMessageStart[3] = 0xd9;", "pchMessageStart[3] = 0xf4;"),
    ("nDefaultPort = 8333;", "nDefaultPort = 19555;"),
    ("genesis = CreateGenesisBlock(1231006505, 2083236893, 0x1d00ffff, 1, 50 * COIN);", "genesis = CreateGenesisBlock(1798494988, 862411, 0x1e0ffff0, 1, 120 * COIN);"),
    ('assert(consensus.hashGenesisBlock == uint256{"000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"});', 'assert(consensus.hashGenesisBlock == uint256{"00000ca78de6d24c8184dc96cb0afb74af43e90e4e03ec5362bf224cc1025514"});'),
    ('assert(genesis.hashMerkleRoot == uint256{"4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b"});', 'assert(genesis.hashMerkleRoot == uint256{"5d9216f7785d26a7e17670673b97cdaac271b69f02eac35d24f9f27b878997ea"});'),
    ("base58Prefixes[PUBKEY_ADDRESS] = std::vector<unsigned char>(1,0);", "base58Prefixes[PUBKEY_ADDRESS] = std::vector<unsigned char>(1,25);"),
    ('bech32_hrp = "bc";', 'bech32_hrp = "byd";'),
    ("vFixedSeeds = std::vector<uint8_t>(std::begin(chainparams_seed_main), std::end(chainparams_seed_main));", "vFixedSeeds.clear();"),
    ("m_assumeutxo_data = {", "m_assumeutxo_data = {}; /*")
]

for old, new in replacements:
    assert old in p, f"Nao encontrado: {old}"
    p = p.replace(old, new, 1)

p = p.replace('vSeeds.emplace_back("', '// vSeeds.emplace_back("')
p = p.replace("chainTxData = ChainTxData{", "*/ chainTxData = ChainTxData{")

with open("src/kernel/chainparams.cpp", "w") as f:
    f.write(p)

print("TODAS AS ALTERACOES DA MOEDA BYD APLICADAS COM SUCESSO!")
