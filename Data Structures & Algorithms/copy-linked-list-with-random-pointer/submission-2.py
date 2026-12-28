"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        head2=None
        dic={}
        head1=head
        while head1!=None:
            head2=Node(head1.val)
            dic[head1]=head2
            head1=head1.next
        
        head1=head
        while head1!=None:
            # print(head1.val)
            dic[head1].next=dic[head1.next] if head1.next else None
            dic[head1].random=dic[head1.random] if head1.random else None
            head1=head1.next

        # for i in dic.values():
        #     print(i.val)

        return dic[head]