import json

with open('some_file.json') as f:
    data = (f.read())

jsn = json.loads(data)
print(type(jsn))
jsn['name'] = 'Bob'
jsn['has_children'] = False
jsn['children_name'] = None
jsn['parents'] = [{
    'mother_name': 'Anna',
    'id': 5,
},
    {
        'father_name': 'Bob',
        'id': 6,
    }]

print(jsn)
str_to_jsn = json.dumps(jsn, indent=2)
with open('some_file.json', 'r') as f:
    jsn_2 = json.load(f)

print((jsn_2))
with open('some_file2.json', 'w') as f:
    # f.write(str_to_jsn)
    json.dump(jsn, f, indent=4)




