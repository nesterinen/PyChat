import json

dsa = [1,2,3,4]
dsa = json.dumps(dsa)

#asd = 'asddasasdasdasdasd'
#asd = '{"1": "asd"}'
asd = dsa
try:
    js = json.loads(asd)
    print(js)
except json.JSONDecodeError:
    print('not a dict')
