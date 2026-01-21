l1=list(map(int,input().split()))
l2=list(map(int,input().split()))
n=len(l1)
for ch in l1:
    for b in l2:
        if ch==b:
            print(ch)
            