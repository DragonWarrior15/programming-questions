"""
https://www.deep-ml.com/problems/903
"""

import torch


class MyReLU(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        # TODO: save anything backward will need, then return the ReLU output
        out = torch.maximum(x, torch.tensor(0))
        ctx.save_for_backward(out)
        return out

    @staticmethod
    def backward(ctx, grad_output):
        # TODO: return dL/dx using the saved tensors and grad_output
        (out,) = ctx.saved_tensors

        # all elements are 1
        grad_current = torch.ones_like(out)

        # wherever out was 0, gradient is also 0
        grad_current[out == 0] = 0

        # element wise multiplication to produce the required output gradient
        grad = torch.mul(grad_current, grad_output)
        return grad
