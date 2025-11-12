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


Contract_address = "0x5FbDB2315678afecb367f032d93F642f64180aa3"
I_deployer = boa.load_partial("fav.vy")
I_contract = I_deployer.at(Contract_address)
    
fav_num = I_contract.retrieve()
print(f'Fav number is {fav_num}')

#update number
new_num = I_contract.store(25)
up_num = I_contract.retrieve()
print(f'Updated number is {up_num}')

#update name
#I_contract.add_person("Steve Smith", 49)
'''for i in range(5):
    inp = input("Enter the name: ")
    n = int(input("Enter the number: "))
    I_contract.add_person(inp, n)
    print(f"Added {inp} with favorite number {n}")
'''
#p_data = I_contract.list_of_people(0)
#print(f'1st Person is: {p_data}')

print("List of all people are: ")
for i in range(5):
    print(I_contract.list_of_people(i))