"""
https://www.deep-ml.com/problems/914
"""

import torch


def cross_entropy(logits, targets):
    # Shift each row so exponentiating large logits cannot overflow.
    shifted = logits - logits.max(dim=-1, keepdim=True).values
    exp_scores = torch.exp(shifted)
    sum_exp = exp_scores.sum(dim=-1, keepdim=True)
    log_probs = shifted - torch.log(sum_exp)

    # Select one correct-class log-probability from each row.
    rows = torch.arange(logits.shape[0], device=logits.device)
    return -log_probs[rows, targets].mean()
