"""
https://www.deep-ml.com/problems/909
"""

from collections.abc import Iterable

import torch


def clip_grad_norm(
    parameters: Iterable[torch.nn.Parameter], max_norm: float
) -> float:
    # TODO: compute total grad norm, scale in-place if it exceeds max_norm, return original norm
    grad = torch.tensor(0.0)

    # convert to list for multiple iterations
    parameters = list(parameters)

    # iterate over parameters and get the gradients
    for param in parameters:
        if param.grad is None:
            # skip
            continue

        # calculate the norm 2 vector
        grad += torch.square(param.grad.detach().norm())

    # get the total grad sqrt
    grad = torch.sqrt(grad)

    if grad > max_norm:
        scaling_factor = max_norm / grad

        # loop and scale the gradient
        for param in parameters:
            if param.grad is not None:
                # inplace modification shorthand
                param.grad.mul_(scaling_factor)

    return float(grad.item())
