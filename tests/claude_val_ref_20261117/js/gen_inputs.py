import random, json
random.seed(118)
fixed=["&HFFFFFFFF","&H7FFFFFFFFFFFFFFF","&HFFFFFFFFFFFFFFFF","&H","&HZZ","&H1F zz","-&H1F","&H 1F","&B102","&O19","1.5e2x","1d2",".5","+7","inf","nan","1.#INF","","0x1F","0b101","0o17","0x","0xZ","-0x1F",".","-","+","5.","1e","1e309","4.9e-324","2.4703282292062327e-324","9007199254740993","\t\n 3","&H10000000000000001","0X1f","1.7976931348623157e308","123456789012345678901234567890"]
alpha="0123456789.eEdD+-&HhOoBbxX _abcfZ\t"
inp=list(fixed)
for i in range(200000):
    inp.append(''.join(random.choice(alpha) for _ in range(random.randint(0,14))))
for i in range(20000):
    s=random.choice(["","-"])+''.join(random.choice("0123456789") for _ in range(random.randint(1,40)))
    if random.random()<.5: s+="."+''.join(random.choice("0123456789") for _ in range(random.randint(0,40)))
    if random.random()<.5: s+="e"+str(random.randint(-350,350))
    inp.append(s)
inp.append("9"*5000); inp.append("0."+"0"*3000+"1e3000"); inp.append("9007199254740993"+"0"*1200+"1e-1200")
with open('inputs.jsonl','w') as f:
    for s in inp: f.write(json.dumps(s)+'\n')
