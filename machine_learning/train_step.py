"""
https://www.deep-ml.com/problems/1219
"""

import torch

def train_step(model, x, y, optimizer, loss_fn):
    """Run one training step and return the pre-update loss as a float.

    Args:
        model: torch.nn.Module to train.
        x: Input batch tensor.
        y: Target batch tensor.
        optimizer: torch.optim optimizer bound to model parameters.
        loss_fn: Callable (pred, y) -> scalar loss tensor.

    Returns:
        float: Loss value computed before optimizer.step().
    """
    # TODO: zero_grad -> forward -> loss -> backward -> step; return float loss
    # first zero out the gradients
    optimizer.zero_grad()

    # do a forward pass through the model
    pred = model(x)

    # calculate loss
    loss = loss_fn(pred, y)

    # backpropagation
    loss.backward()

    # step in optimizer to update model parameters
    optimizer.step()

    return float(loss.item())
