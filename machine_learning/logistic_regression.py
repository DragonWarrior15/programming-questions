"""
https://www.deep-ml.com/problems/106
"""

import torch


def train_logreg(
    X: torch.Tensor, y: torch.Tensor, learning_rate: float, iterations: int
) -> tuple[list[float], list[float]]:
    """
    Train logistic regression using gradient descent with BCE loss.

    Args:
        X: Feature matrix of shape (n_samples, n_features) as Tensor
        y: Binary labels of shape (n_samples,) as Tensor
        learning_rate: Step size for gradient descent
        iterations: Number of training iterations

    Returns:
        Tuple of (coefficients, losses) where:
        - coefficients: List of learned weights (bias first, then feature weights), rounded to 4 decimals
        - losses: List of BCE loss values at each iteration, rounded to 4 decimals

    Notes:
        - Initialize all coefficients to zero
        - Add bias column as FIRST column of X
        - Use sum-based BCE loss: -sum(y*log(p) + (1-y)*log(1-p))
    """
    # Your code here
    n_samples = X.shape[0]
    n_features = X.shape[1]
    # first add the column of ones to the X matrix
    X = torch.cat(
        (torch.ones((n_samples, 1)), X),
        dim=1,
    )

    # convert y to be float
    y = torch.tensor(y, dtype=X.dtype)

    # create a coefficient vector, including the bias
    coefs = torch.zeros((n_features + 1,))

    losses = []
    # run the gradient calculation in a loop
    for _ in range(iterations):
        preds = torch.sigmoid(torch.matmul(X, coefs))
        loss = -torch.sum(
            torch.matmul(y, torch.log(preds))
            + torch.matmul(1 - y, torch.log(1 - preds)),
            dim=0,
        )
        losses.append(round(loss.item(), 4))

        # gradient update
        grad = torch.matmul(X.T, preds - y)
        coefs -= learning_rate * grad

    return [[round(x, 4) for x in coefs.tolist()], losses]
