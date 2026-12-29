import torch

def cramers_rule(A: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """
    Solve system of linear equations Ax = b using Cramer's Rule.
    Returns solution vector x or -1 if no unique solution exists.
    """
    det_A = torch.linalg.det(A)
    if det_A == 0:
        return -1
    out = torch.empty(A.size(0))
    for i in range(A.size(0)):
        A_tmp = A.clone()
        A_tmp[:, i] = b
        out[i] = torch.linalg.det(A_tmp) / det_A
    return out
    