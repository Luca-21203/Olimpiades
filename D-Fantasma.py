n = int(input())
for i in range(n):
    s = input()
    x = s.split()
    l = []
    for e in x:
        if int(e) !=0:
            l.append(int(e))
    if l.len()%2==1:
        print("PARANORMAL")
    else:
        acabat = False
        while not acabat:
            i=0
            while l [i]>0:
                i = i + 1
            if l[i]>0:
                print("PARANORMAL")
            else:
                l[i-1]==-l[i]