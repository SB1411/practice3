n=input()
v=["a","e","i","o","u"]
freq={}
for ch in n:
    if ch in v:
        freq[ch]=freq.get(ch,0)+1
print(freq)
        