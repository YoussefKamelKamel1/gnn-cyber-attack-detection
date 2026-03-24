from cybergnn.evaluation import precision_recall_f1


def test_precision_recall_f1() -> None:
    p, r, f1 = precision_recall_f1(tp=8, fp=2, fn=2)
    assert round(p, 2) == 0.80
    assert round(r, 2) == 0.80
    assert round(f1, 2) == 0.80
