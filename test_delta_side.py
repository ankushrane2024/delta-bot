import json
from api_client import DeltaIndiaClient

with open('api_credentials.json', 'r') as f:
    creds = json.load(f)

demo_keys = creds.get('demo', {})
api_key = demo_keys.get('api_key')
api_secret = demo_keys.get('api_secret')

client = DeltaIndiaClient(
    base_url='https://testnet-api.delta.exchange',
    api_key=api_key,
    api_secret=api_secret
)
client.skip_isolation_guard = True

# Get options products
res = client.request('GET', '/v2/products')
products = res.get('result', [])
opt = next((p for p in products if p['contract_type'] == 'call_options' and 'BTC' in p['symbol']), None)

if opt:
    print(f"Placing SELL order for {opt['symbol']} (Product ID {opt['id']})")
    order_res = client.place_order(opt['id'], 'sell', 10)
    print("Order Response:", json.dumps(order_res, indent=2))
    
    pos_res = client.get_positions()
    print("Positions Response:", json.dumps(pos_res, indent=2))
else:
    print("No option found")
