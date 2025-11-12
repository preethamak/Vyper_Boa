import boa
from eth_account import Account
from boa.network import  NetworkEnv, EthereumRPC

print("Hi")
rpc = "http://127.0.0.1:8545"
env = NetworkEnv(EthereumRPC(rpc))
print(rpc)
boa.set_env(env)

private_key = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
my_acc = Account.from_key(private_key)
boa.env.add_account(my_acc, force_eoa=True)

dep_contract = boa.load("b.vy")
print(dep_contract)