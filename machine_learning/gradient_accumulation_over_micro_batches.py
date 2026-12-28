"""
https://www.deep-ml.com/problems/912
"""

import torch

def accumulated_step(model, micro_batches, optimizer, criterion):
    # TODO: zero grads, accumulate over micro-batches with proper scaling, step once, return mean loss
    # first zero out the gradients
    optimizer.zero_grad()

    N = len(micro_batches)

    loss_list = []

    # loop over the batches
    for x, y in micro_batches:
        # do a forward pass
        pred = model(x)

        # calculate loss
        loss = criterion(pred, y) / N
        loss_list.append(loss)

        # backpropagation
        loss.backward()

    # step using the optimizer to update params
    optimizer.step()

    return float(sum(loss_list).item())