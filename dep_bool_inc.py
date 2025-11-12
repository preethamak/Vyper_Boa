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

contract_address = "0x959922bE3CAee4b8Cd9a407cc3ac1C251C2007B1"
b_dep = boa.load_partial("b.vy")
b_con = b_dep.at(contract_address)

print(b_dep)
print(b_con)

val = b_con.getbool()
print(f'Value at start is {val}')

b_con.setbool(False)

val1 = b_con.getbool()
print(f'After setting value is {val1}')

b_con.setbool(True)

val2 = b_con.getbool()
print(f'Again changing value is {val2}')

''' akprajwal@akprajwal in repo: web3/boa_basics on  main +67/- [!?] is 󰏗 v0.1.0 via  v3.13.7 (boa_basics) on ☁️  (us-east-1) on ☁️  1ms22ci046@msrit.edu 
[✖] 󰛓  python dep_bool_inc.py
Hi
http://127.0.0.1:8545
<boa.contracts.vyper.vyper_contract.VyperDeployer object at 0x7fdf3c6dde80>
<b.vy at 0x959922bE3CAee4b8Cd9a407cc3ac1C251C2007B1, compiled with vyper-0.4.3+bff19ea2>
<storage: ToF=True>
Value at start is True
tx broadcasted: 0x830ff0f55b4f9a352751182796098b4bbbb78d42f43706ea0ac4331e53a93fd9
0x830ff0f55b4f9a352751182796098b4bbbb78d42f43706ea0ac4331e53a93fd9 mined in block 0xb2ac924152ee7951a7341943a9a2e7fdb8d95a015d2f9900314db6ecc7153fc9!
After setting value is False

 akprajwal@akprajwal in repo: web3/boa_basics on  main +67/- [!?] is 󰏗 v0.1.0 via  v3.13.7 (boa_basics) on ☁️  (us-east-1) on ☁️  1ms22ci046@msrit.edu 
 󰛓 ❯ python dep_bool_inc.py
Hi
http://127.0.0.1:8545
<boa.contracts.vyper.vyper_contract.VyperDeployer object at 0x7f9a45f74ad0>
<b.vy at 0x959922bE3CAee4b8Cd9a407cc3ac1C251C2007B1, compiled with vyper-0.4.3+bff19ea2>
<storage: ToF=False>
Value at start is False
tx broadcasted: 0x4fefeb74992b35212e3aaa2a7d51f6714921d7c913f53a7fb1bc12ae04cbf957
0x4fefeb74992b35212e3aaa2a7d51f6714921d7c913f53a7fb1bc12ae04cbf957 mined in block 0x531fb04a72934f66b5f8e180a1701afa1f9435d39853131e0e74701ae76977c1!
After setting value is False
tx broadcasted: 0x58c804557bcc4c0ae6bc8027c5343d926f76324c12d889cc5d43e110b9792727
0x58c804557bcc4c0ae6bc8027c5343d926f76324c12d889cc5d43e110b9792727 mined in block 0xdb46b344924292b370ded36663943c3ca3a3f0234057afc811403cb9c21af837!
Again changing value is True

 akprajwal@akprajwal in repo: web3/boa_basics on  main +67/- [!?] is 󰏗 v0.1.0 via  v3.13.7 (boa_basics) on ☁️  (us-east-1) on ☁️  1ms22ci046@msrit.edu 
 󰛓 ❯ 
 
 Here when deployed contract for second time, it gives that, value at start is false, even though its set for true in the contract.
 It is because, in the previous transaction, at the last call, I had set variable value to false.
 So, it prints false at the start.'''