
class Node:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add_child(self, child):
        self.children.append(child)

    def display(self, level=0):
        print("  " * level + self.name)

        for child in self.children:
            child.display(level + 1)

def find_node(node, target):
    if node.name == target:
        return True

    for child in node.children:
        if find_node(child, target):
            return True

    return False

def bfs(root):
    queue = [root]
    index = 0 
    while index < len(queue):
        current = queue[index]
        index += 1

        print(current.name, end=" ")

        queue += current.children

def tree_depth(root):
    depth = 0 
    level = [root]

    while level:
        depth += 1

        next_level = []

        for node in level:
            next_level += node.children 

        level = next_level
    
    return depth


root = Node("Root")
child1 = Node("Child1")
child2 = Node("Child2")

grandchild1 = Node("Grandchild1")
grandchild2 = Node("Grandchild2")
grandchild3 = Node("Grandchild3")
grandchild4 = Node("Grandchild4")

grandgrandchild1 = Node("Grandgrandchild1")

root.add_child(child1)
root.add_child(child2)

child1.add_child(grandchild1)
child1.add_child(grandchild2)
child2.add_child(grandchild3)
child2.add_child(grandchild4)

grandchild1.add_child(grandgrandchild1)

#print(find_node(root ,"Grandgrandchild11"))
print(tree_depth(root))
#bfs(root)
#root.display()

