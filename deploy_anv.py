import boa
#from dotenv import load_dotenv
from boa.network import NetworkEnv, EthereumRPC
from eth_account import Account

#load_dotenv()
print("Hi")

rpc = "http://127.0.0.1:8545"
env = NetworkEnv(EthereumRPC(rpc))
print(rpc)
boa.set_env(env)

private_key = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
my_acc = Account.from_key(private_key)
boa.env.add_account(my_acc, force_eoa=True)

deploy_contract = boa.load("fav.vy")
start_num = deploy_contract.retrieve()
print(f"Starting fav number at the time of contract initialization is {start_num}")

set_num = deploy_contract.store(10)
print(f'Number stored after calling store function is {set_num}')
