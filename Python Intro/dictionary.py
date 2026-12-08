nd = {'key1': 'dictionary 1', 'key2': {'fname': 'Ali', 'lname': 'hyder'}}
print(nd['key2'])

print(nd['key2']['fname'])

#using loop in dict
for key in nd['key2']:
    print(key)

for key, value in nd['key2'].items():
    print(f"{key}: {value}")

for values in nd['key2'].values():
    print(values)

#checking the keys and values in dictionary
print(nd.keys())
print(nd.values())

