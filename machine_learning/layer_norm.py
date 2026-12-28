"""
https://www.deep-ml.com/problems/908
"""

import torch


def layer_norm(x: torch.Tensor, gamma, beta, eps=1e-5):
    # TODO: normalize over the last dim, then affine-transform with gamma and beta
    # calculate mean
    mean_ = torch.mean(x, dim=-1, keepdim=True)

    # variance, correction is 0 to calculate the biased variance
    var_ = torch.var(x, dim=-1, keepdim=True, correction=0)

    # apply the transformation
    # y = gamma * ((x - mean_)/(sqrt(var_ + epsilon))) + beta
    # where * is element wise
    y = (gamma * ((x - mean_) / (torch.sqrt(var_ + eps)))) + beta

    return y
