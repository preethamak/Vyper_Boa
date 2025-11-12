import boa

print("Hi")

deploy_contract = boa.load("fav.vy")
print(type(deploy_contract))
print(deploy_contract)

print("Fav number at start is")
n_num = deploy_contract.retrieve()

print(n_num)

deploy_contract.store(5)
s_num = deploy_contract.retrieve()
print(s_num)