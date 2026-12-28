"""
https://www.deep-ml.com/problems/957
"""

import numpy as np


def batched_causal_self_attention(X, W_query, W_key, W_value):
    """
    Batched causal self-attention.

    Args:
        X: nested list of shape (B, T, d_in)
        W_query, W_key, W_value: nested lists of shape (d_in, d_out)

    Returns:
        Nested list of shape (B, T, d_out) -- the context vectors.
    """
    # Your code here
    # first convert everything to np arrays
    X = np.array(X)
    W_query = np.array(W_query)
    W_key = np.array(W_key)
    W_value = np.array(W_value)
    d_out = W_query.shape[1]
    T = X.shape[1]

    # create a mask that identifies positions where we want to do inf
    # score for softmax, effectively putting the logit values to 0
    # k = 1 so that the main diagonal is not included
    future_mask = np.triu(np.ones((T, T)), k = 1).astype(bool)

    # calculate K,Q,V arrays, @ does matrix multiplication
    K = X @ W_key # B, T, d_out
    Q = X @ W_query
    V = X @ W_value

    # calculate attention
    # ((Q * K.T)/sqrt(d_out)) * V
    # for transpose, consider only the last two axes, not the batch dimension
    K_ = K.swapaxes(-1, -2)
    scores = (Q @ K_)/np.sqrt(d_out)
    
    # apply attention mask
    scores[:, future_mask] = -np.inf

    # edge case handling for large scores.. softmax is invariant to shifting
    # all elements by the same amount
    scores = scores - np.max(scores, axis=-1, keepdims=True)

    # calculate softmax and then attention
    attn = np.exp(scores)
    # keepdims True for correct broadcasting
    attn = attn/np.sum(attn, axis=2, keepdims=True)
    attn = attn @ V

    return attn.tolist()
