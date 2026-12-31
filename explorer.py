#!/usr/bin/env python3
import http.server, socketserver, subprocess, json, urllib.parse, html

CLI = "./build/bin/byd-cli"
PORT = 8080

def rpc(*args):
    p = subprocess.run([CLI, *args], capture_output=True, text=True)
    if p.returncode != 0:
        return None, p.stderr.strip()
    try:
        return json.loads(p.stdout), None
    except:
        return p.stdout.strip(), None

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(parsed.query).get("q", [""])[0].strip()
        
        info, _ = rpc("getmininginfo")
        blocks = info.get("blocks", 0) if isinstance(info, dict) else "?"
        diff = round(info.get("difficulty", 0), 6) if isinstance(info, dict) else "?"
        peers, _ = rpc("getconnectioncount")

        resultado = ""
        if q:
            if q.isdigit():
                bhash, err = rpc("getblockhash", q)
                if bhash:
                    blk, _ = rpc("getblock", bhash)
                    resultado = f"<h3>Bloco #{html.escape(q)}</h3><pre>{html.escape(json.dumps(blk, indent=2))}</pre>"
                else:
                    resultado = f"<p class='err'>Bloco não encontrado: {html.escape(str(err))}</p>"
            elif len(q) == 64:
                blk, err = rpc("getblock", q)
                if blk:
                    resultado = f"<h3>Bloco {html.escape(q)}</h3><pre>{html.escape(json.dumps(blk, indent=2))}</pre>"
                else:
                    tx, err_tx = rpc("getrawtransaction", q, "true")
                    if tx:
                        resultado = f"<h3>Transação (TXID)</h3><pre>{html.escape(json.dumps(tx, indent=2))}</pre>"
                    else:
                        resultado = f"<p class='err'>Hash não encontrado na blockchain.</p>"
            elif q.startswith("byd1"):
                val, _ = rpc("validateaddress", q)
                utxo, _ = rpc("scantxoutset", "start", json.dumps([f"addr({q})"]))
                if isinstance(utxo, dict):
                    saldo = utxo.get("total_amount", 0)
                    qtd = len(utxo.get("unspents", []))
                    resultado = f"<h3>Endereço: {html.escape(q)}</h3><p><b>Saldo Disponível:</b> {saldo} BYD ({qtd} UTXOs)</p><pre>{html.escape(json.dumps(utxo, indent=2))}</pre>"
                else:
                    resultado = f"<h3>Validação de Endereço</h3><pre>{html.escape(json.dumps(val, indent=2))}</pre>"
            else:
                resultado = "<p class='err'>Digite um número de bloco, hash (64 caracteres) ou endereço byd1...</p>"

        page = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BYD Block Explorer</title>
<style>
body{{font-family:sans-serif;background:#0f172a;color:#f8fafc;max-width:850px;margin:0 auto;padding:20px}}
h1{{color:#38bdf8}} .card{{background:#1e293b;padding:15px;border-radius:8px;margin-bottom:20px}}
input{{width:72%;padding:10px;border-radius:6px;border:1px solid #334155;background:#0f172a;color:#fff}}
button{{padding:10px 18px;border-radius:6px;border:none;background:#0284c7;color:#fff;font-weight:bold;cursor:pointer}}
pre{{background:#020617;padding:12px;border-radius:6px;overflow-x:auto;font-size:12px}} .err{{color:#f87171}}
</style></head><body>
<h1>🔍 BYD Core — Explorador de Blocos</h1>
<div class="card"><b>Altura Atual:</b> {blocks} blocos &nbsp;|&nbsp; <b>Dificuldade:</b> {diff} &nbsp;|&nbsp; <b>Nós Conectados:</b> {peers}</div>
<div class="card"><form method="GET">
<input name="q" placeholder="Número do bloco, TXID ou endereço byd1..." value="{html.escape(q)}">
<button type="submit">Pesquisar</button></form></div>
{f'<div class="card">{resultado}</div>' if resultado else ''}
</body></html>"""

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode("utf-8"))

    def log_message(self, format, *args): pass

print(f"Explorador BYD rodando em: http://localhost:{PORT}")
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    httpd.serve_forever()
