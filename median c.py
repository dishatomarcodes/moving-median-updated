#!/usr/bin/env python
# coding: utf-8

# In[18]:


# Initialize the moving median filter
def medfilt_init(data, length, init):

    data.length = length
    data.kernel = [init] * length
    data.oldest = 0


# In[21]:


# Moving median filter
def medfilt(data, input_value):
# Replace the oldest value
    data.kernel[data.oldest] = input_value
 # Move to the next oldest position
    data.oldest = (data.oldest + 1) % data.length
# Sort the current window
    sorted_kernel = sorted(data.kernel)
        # Calculate minimum, median, and maximum
    minimum = sorted_kernel[0]
    median = sorted_kernel[data.length // 2]
    maximum = sorted_kernel[-1]

    return median, minimum, maximum


# In[22]:


get_ipython().run_line_magic('run', 'median_h.ipynb')

data = MedfiltData()

size = int(input("Enter kernel size: "))
initial = float(input("Enter initial value: "))

medfilt_init(data, size, initial)

n = int(input("How many values do you want to enter? "))

for i in range(n):

    value = float(input(f"Enter value {i+1}: "))

    median, minimum, maximum = medfilt(data, value)

    print("Median =", median)
    print("Minimum =", minimum)
    print("Maximum =", maximum)
    print("----------------")


# In[ ]:




