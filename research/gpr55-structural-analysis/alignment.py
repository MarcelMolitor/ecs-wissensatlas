import numpy as np

def align(mobile, reference):
    """Fit matched Nx3 coordinates using a proper rotation, without reflection."""
    x, y = np.asarray(mobile, float), np.asarray(reference, float)
    if x.shape != y.shape or x.ndim != 2 or x.shape[1] != 3 or len(x) < 3:
        raise ValueError('Need at least three matched 3D points')
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError('Nonfinite coordinate')
    a, b = x-x.mean(0), y-y.mean(0)
    if min(np.linalg.matrix_rank(a), np.linalg.matrix_rank(b)) < 2:
        raise ValueError('Degenerate fit geometry')
    u, _, vt = np.linalg.svd(a.T @ b)
    correction = np.eye(3)
    correction[-1,-1] = np.sign(np.linalg.det(u @ vt))
    rotation = u @ correction @ vt
    translation = y.mean(0)-x.mean(0) @ rotation
    return rotation, translation

def metrics(mobile, reference, rotation, translation):
    x, y = np.asarray(mobile,float), np.asarray(reference,float)
    if x.shape != y.shape or x.ndim != 2 or x.shape[1] != 3 or not len(x):
        raise ValueError('Need matched nonempty Nx3 coordinates')
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError('Nonfinite coordinate')
    d = np.linalg.norm(x @ rotation + translation-y, axis=1)
    return {'n':len(d),'rmsd_angstrom':float(np.sqrt(np.mean(d*d))), 'median_angstrom':float(np.median(d))}

if __name__ == '__main__':
    p = np.array([[0,0,0],[1,0,0],[0,2,0],[0,0,3]],float)
    q = p @ np.array([[0,-1,0],[1,0,0],[0,0,1]]) + [4,5,6]
    r,t = align(p,q)
    assert np.isclose(np.linalg.det(r),1)
    assert metrics(p,q,r,t)['rmsd_angstrom'] < 1e-10
    mirror = p * [-1,1,1]
    r,t = align(p,mirror)
    assert np.isclose(np.linalg.det(r),1)
    assert metrics(p,mirror,r,t)['rmsd_angstrom'] > 0.1
    for bad in (np.zeros((4,3)), np.full((4,3),np.nan)):
        try: align(bad,p)
        except ValueError: pass
        else: raise AssertionError('Invalid input accepted')
    print('PASS: rigid transform, reflection rejection, degenerate geometry, nonfinite coordinates')
