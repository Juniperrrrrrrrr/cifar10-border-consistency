import numpy as np
from src.train import augmentation

def test_augmentation_is_shared_replayable_and_nonzero():
    ids=np.arange(45000,dtype=np.int64)
    a=augmentation(17,0,ids);b=augmentation(17,0,ids)
    assert a[3]==b[3]
    for x,y in zip(a[:3],b[:3]):np.testing.assert_array_equal(x,y)
    assert len(np.unique(a[0]))==len(ids)
    assert np.all(np.any(a[2]!=0,axis=1))
    assert np.all(np.abs(a[2])<=4)
    assert augmentation(17,1,ids)[3]!=a[3]
    assert augmentation(29,0,ids)[3]!=a[3]
