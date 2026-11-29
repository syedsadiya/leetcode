# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:

  def rotateRight(
      self, head: ListNode | None, k: int
  ) -> ListNode | None:
    if not head or not head.next or k == 0:
      return head

    # 1. Compute length and locate current tail
    length = 1
    tail = head
    while tail.next:
      tail = tail.next
      length += 1

    # 2. Effective right rotations needed
    steps = k % length
    if steps == 0:
      return head

    # 3. Connect tail to head to form a cycle, then cut after new tail
    tail.next = head
    new_tail_pos = length - steps - 1
    new_tail = head
    for _ in range(new_tail_pos):
      new_tail = new_tail.next

    new_head = new_tail.next
    new_tail.next = None

    return new_head