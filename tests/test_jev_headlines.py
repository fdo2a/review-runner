import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bin'))
import jev_headlines as H

def test_only_strong_opposition_is_a_hint():
    def post(body, key, timeout):
        assert len(body['questions']) == 3 and key == 'test'
        answers = {}
        for q, p in zip(body['questions'], [.97, .61, .05]):
            answers[q] = dict(type='choice', choice='opposed' if p > .5 else 'other',
                              confidence=max(p,1-p), probabilities=dict(opposed=p, other=1-p))
        return dict(model=body['model'], answers=answers)
    assert H.classify([['A', 'B'], ['B', 'C'], ['A', 'C']], 'test', post) == '100'
    with pytest.raises(H.J.SchemaError):
        H.classify([['A', 'B']]*3, 'test', lambda *a, **k: dict(model='wrong', answers={}))

@pytest.mark.parametrize('pairs', [[], [['a','b']]*7, [['a', 'b', 'c']], [['x'*301, 'y']], [['a', {}]]])
def test_bounded(pairs):
    with pytest.raises(ValueError):
        H.classify(pairs, 'test', lambda *a, **k: pytest.fail())
