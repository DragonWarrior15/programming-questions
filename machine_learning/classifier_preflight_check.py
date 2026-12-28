"""
https://www.deep-ml.com/problems/2346
"""

import copy
import math

import torch
import torch.nn as nn
import torch.nn.functional as F


def preflight(
    model,
    x,
    y,
    num_classes,
    steps=100,
    lr=0.01,
    init_tol=0.3,
    overfit_target=0.05,
):
    """Run the shape, init-loss and overfit-one-batch checks; return the report dict."""
    return_dict = {
        k: None
        for k in [
            "shape_ok",
            "init_loss",
            "expected_init_loss",
            "init_loss_ok",
            "trainable_params",
            "overfit_ok",
        ]
    }

    # expected init loss by a uniformly spread out probability distribution
    # cross entropy = -sigma(y ln p) for a single class, p = 1/num classes
    # so for a single example (or averaged across all classes is also same)
    # -ln(1/num classes) = ln(num classes)
    return_dict["expected_init_loss"] = round(math.log(num_classes), 3)

    # return the initial model state before returning from this function
    was_training = model.training

    # check for trainable parameters
    trainable_params = sum(
        parameter.numel()
        for parameter in model.parameters()
        if parameter.requires_grad
    )

    return_dict["trainable_params"] = trainable_params

    # check if the output shape is expected
    model.eval()
    with torch.no_grad():
        out = model(x)

        return_dict["shape_ok"] = out.shape == (len(y), num_classes)

        if not return_dict["shape_ok"]:
            return_dict["init_loss_ok"] = False
            return_dict["overfit_ok"] = False
            model.train(was_training)
            return return_dict

    # check for initial loss
    with torch.no_grad():
        loss = nn.CrossEntropyLoss()
        return_dict["init_loss"] = round(float(loss(out, y).item()), 3)

    # validate tolerance
    return_dict["init_loss_ok"] = (
        abs(return_dict["init_loss"] - return_dict["expected_init_loss"])
        <= init_tol
    )

    if trainable_params == 0:
        return_dict["overfit_ok"] = False
        model.train(was_training)
        return return_dict

    # check for overfitting
    # create a model copy
    model_copy = copy.deepcopy(model)

    model_copy.eval()

    optimizer = torch.optim.Adam(model_copy.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()

    for _ in range(steps):
        # zero out gradients
        optimizer.zero_grad()

        # run the normal loop
        out = model_copy(x)
        loss = loss_fn(out, y)
        loss.backward()
        optimizer.step()

    # check for final loss
    with torch.no_grad():
        loss_fn = nn.CrossEntropyLoss()
        out = model_copy(x)
        loss_overfit = float(loss_fn(out, y).item())
        return_dict["overfit_ok"] = loss_overfit < overfit_target

    model.train(was_training)
    return return_dict
