#Breadth first search
g=[[0,1,1,1,0],[1,0,0,0,0],[1,0,0,0,0],[1,0,0,0,1],[0,0,0,0,1]]
visited=[]
next=[]
src=1
i=0
next.append(src)
while(i<=len(next)-1):
    curr=next[i]
    visited.append(curr)
    for j in range(0,4+1,1):
        if(g[curr][j]==1 and j not in next and j not in visited):
            next.append(j)
    i+=1
print(next)
