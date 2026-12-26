"""Model the fictional selection exercise. No directory or delivery service."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Preview:
    recipient: str
    message: str

def review(preview, approved, available):
    if preview.recipient not in available:
        return 'keep selection and pause'
    if preview != approved:
        return 'show for review'
    return 'matches review only'

fees = {'A': 'free initial consultation', 'B': None}
saved = Preview('B', 'Could we talk on Tuesday?')
if fees[saved.recipient] is not None:
    raise ValueError('The fee for B must remain unknown')
print('B has no stated fee.')
for preview, decision, visible, expected in [
    (saved, None, {'A', 'B'}, 'show for review'),
    (saved, saved, {'A'}, 'keep selection and pause'),
    (replace(saved, recipient='A'), saved, {'A', 'B'}, 'show for review'),
    (replace(saved, message='Friday?'), saved, {'B'}, 'show for review'),
    (saved, saved, {'B'}, 'matches review only')]:
    outcome = review(preview, decision, visible)
    if outcome != expected:
        raise ValueError(expected)
    print(preview.recipient, '→', outcome)
