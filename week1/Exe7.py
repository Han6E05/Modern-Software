# Day 7 — Mini project: minibatch generator with augmentation
#
# Goal: implement BatchLoader generator yielding shuffled minibatches and apply a simple augmentation (horizontal flip) to image arrays. No external libraries required beyond NumPy and PIL (optional).
# Difficulty: Medium — 60–120 min
#
# Problem: given X (numpy array of images shape (N,H,W,C)) and y (labels), implement class that yields (batch_X, batch_y) each epoch, with options shuffle=True and augment=True (where augment randomly flips images horizontally with p=0.5).


import numpy as np

class BatchLoader:
    pass


X = np.random.randint(0,255,(10,8,8,3), dtype=np.uint8)
y = np.arange(10)
loader = BatchLoader(X, y, batch_size=4, shuffle=False, augment=True)
batches = list(loader)
assert sum(len(b[0]) for b in batches) == 10
print("Day7 OK")
