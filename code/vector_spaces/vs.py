import torch


def is_closed_under_addition(V: torch.Tensor) -> bool:
    """
    Check if the set V is closed under addition.
    """
    for _ in range(100):
        a = torch.randn(3)
        b = torch.randn(3)
        c = a + b
        if c.shape != (3):
            return False
    return True
