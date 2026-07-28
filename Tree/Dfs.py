g=[[0,1,1,1,0],[1,0,0,0,0],[1,0,0,0,0],[1,0,0,0,1],[0,0,0,0,1]]
path=[]
visited=[]
src=1
dest=4
path.append(src)
while(path[len(path)-1]!=dest):
    curr=path[len(path)-1]
    visited.append(curr)
    deadend=0
    for j in range(0,4+1,1):
        if(g[curr][j]==1 and j not in path and j not in visited):
            path.append(j)
            deadend=1
            break
    if deadend==0:
        path.pop()
print(path)
