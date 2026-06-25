#!/usr/bin/env python
# coding: utf-8

# In[4]:


class MedfiltNode:
    ...

class MedfiltData:
    ...


# In[9]:


import heapq

class MedianH:

    def __init__(self):
        self.max_heap = []
        self.min_heap = []

    def insert(self, num):

        heapq.heappush(self.max_heap, -num)

        value = -heapq.heappop(self.max_heap)
        heapq.heappush(self.min_heap, value)

        if len(self.min_heap) > len(self.max_heap):
            value = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -value)

    def get_median(self):

        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]

        return (-self.max_heap[0] + self.min_heap[0]) / 2

    def get_min(self):

        all_values = [-x for x in self.max_heap] + self.min_heap
        return min(all_values)

    def get_max(self):

        all_values = [-x for x in self.max_heap] + self.min_heap
        return max(all_values)


# In[11]:


median_h = MedianH()

n = int(input("Enter number of elements: "))

for i in range(n):
    x = int(input("Enter element: "))
    median_h.insert(x)

print("Median =", median_h.get_median())
print("Minimum =", median_h.get_min())
print("Maximum =", median_h.get_max())


# In[ ]:




