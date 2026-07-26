class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None

#Initial Head creation

temp=Node(10)
head=temp
tail=temp

#second Node
temp=Node(20)
tail.right=temp
temp.left=tail
tail=temp


#third node
temp=Node(30)
tail.right=temp
temp.left=tail
tail=temp

#fourth node
temp=Node(40) #node creation
tail.right=temp  #adding right
temp.left=tail    #adding left
tail=temp         #fixing tail (last node)

#fifth node
temp=Node(50)
tail.right=temp
temp.left=tail
tail=temp

#Stack
print("----------------STACK------------------")
tail=tail.left
head.right=None
x=tail
while(x!=None):
    print(x.data)
    x=x.left
