"""Synthetic regression tests for checks.py; no real Data-VF required."""
import csv
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import checks as qc


def box(**changes):
    b = dict(frame='s01f00', id='1', cls='Car', x=0., y=0., z=0.8,
             l=4.4, w=1.9, h=1.6, yaw=0., occluded=False)
    b.update(changes)
    return b


def cloud(x=(-2,2), y=(-.8,.8), z=.8):
    return np.array([(a,b,z,1.) for a in np.linspace(*x, 12)
                     for b in np.linspace(*y, 10)])


class TestChecks(unittest.TestCase):
    def test_ground(self):
        ground = np.array([(x,y,.10*x+.05*y,1.) for x in np.linspace(-4,4,81)
                           for y in np.linspace(-2.5,2.5,51)])
        b=box()
        ctx=qc.Context(ground,[b])
        self.assertAlmostEqual(ctx.ground_z(b),0.,delta=.06)
        self.assertEqual(qc.rule_day(b,ctx), [])
        self.assertEqual(qc.rule_day(box(z=1.3),ctx), ['E2'])
        self.assertIsNone(qc.Context(ground[ground[:,0]>2.5],[b]).ground_z(b))

    def test_ground_sparse(self):
        b=box()
        self.assertIsNone(qc.Context(cloud()[:4],[b]).ground_z(b))

    def test_size(self):
        b=box()
        c=qc.Context(cloud(),[b])
        self.assertEqual(qc.rule_size(b,c), [])
        self.assertEqual(qc.rule_size(box(w=3.2),c), ['E3'])

    def test_points(self):
        b=box()
        self.assertEqual(qc.rule_pts(b,qc.Context(cloud(),[b])), [])
        self.assertEqual(qc.rule_pts(b,qc.Context(np.empty((0,4)),[b])), ['E6'])

    def test_duplicate(self):
        a=box(); b=box(id='2',x=.1,yaw=.03)
        self.assertGreater(qc._iou_3d(a,b), .8)
        self.assertAlmostEqual(qc._iou_3d(a,a),1.)
        self.assertAlmostEqual(qc._iou_3d(a,box(yaw=math.pi)),1.)
        self.assertAlmostEqual(qc._iou_3d(a,box(yaw=math.pi/2)),1.9**2/(2*4.4*1.9-1.9**2))
        self.assertAlmostEqual(qc._iou_3d(a,b),qc._iou_3d(b,a))
        self.assertEqual(qc.rule_duplicate(a,qc.Context(cloud(),[a,b])), ['E6'])
        for other in (box(id='2',x=6), box(id='2',z=4),box(id='2',x=4.4)):
            self.assertEqual(qc.rule_duplicate(a,qc.Context(cloud(),[a,other])), [])

    def test_center(self):
        b=box()
        def vol(x):
            return np.array([(a,y,z,1.) for a in np.linspace(*x,14)
                 for y in np.linspace(-.85,.85,9) for z in np.linspace(.2,1.4,5)])
        pts=vol((-.35,2.15)); c=qc.Context(pts,[b])
        self.assertEqual(qc.rule_center_offset(b,c), ['E7'])
        self.assertEqual(qc.rule_center_offset(b,qc.Context(vol((-2,2)),[b])), [])
        self.assertEqual(qc.rule_center_offset(box(occluded=True),c), [])
        self.assertEqual(qc.rule_center_offset(box(x=31),c), [])
        self.assertEqual(qc.rule_center_offset(b,qc.Context(np.empty((0,4)),[b])), [])
        # A single visible planar face must not be mistaken for displaced center.
        self.assertEqual(qc.rule_center_offset(b,qc.Context(cloud(x=(.2,2.0)),[b])), [])
        pts[:,:2]=pts[:,:2] @ np.array([[0,1],[-1,0]])
        rot=box(yaw=math.pi/2)
        self.assertEqual(qc.rule_center_offset(rot,qc.Context(pts,[rot])), ['E7'])

    def test_aspect(self):
        b=box(); c=qc.Context(cloud(),[b])
        self.assertEqual(qc.rule_aspect_ratio(b,c), [])
        self.assertEqual(qc.rule_aspect_ratio(box(l=3.3,w=2.4),c), ['E3'])
        for cls,ranges in qc.SIZES.items():
            dims=[(a+b)/2 for a,b in ranges]
            self.assertEqual(qc.rule_aspect_ratio(box(cls=cls,l=dims[0],w=dims[1],h=dims[2]),c), [])

    def test_distribution(self):
        b=box(w=3.)
        pts=np.array([(x,y,z,1.) for x in np.linspace(-2,2,12)
                    for y in np.linspace(-.5,.5,9) for z in np.linspace(.2,1.4,5)])
        c=qc.Context(pts,[b])
        self.assertEqual(qc.rule_point_distribution(b,c), ['E3'])
        self.assertEqual(qc.rule_point_distribution(box(),c), [])
        self.assertEqual(qc.rule_point_distribution(box(w=3.,occluded=True),c), [])
        self.assertEqual(qc.rule_point_distribution(b,qc.Context(cloud(),[b])), [])

    def test_occlusion(self):
        b=box(x=15.)
        # Lower rays hit foreground at x=8; upper rays reach the box front.
        target=np.array([(12.8,y,z,1.) for y in np.linspace(-.85,.85,24)
                         for z in np.linspace(.1,1.5,20)])
        partial=target.copy()
        lower=partial[:,2]<.85
        partial[lower,:3]*=8/12.8
        self.assertEqual(qc.rule_occlusion(b,qc.Context(partial,[b])), ['E8'])
        self.assertEqual(qc.rule_occlusion(b,qc.Context(target,[b])), [])
        self.assertEqual(qc.rule_occlusion(box(x=15.,occluded=True),qc.Context(partial,[b])), [])
        self.assertEqual(qc.rule_occlusion(b,qc.Context(partial[lower],[b])), [])
        self.assertEqual(qc.rule_occlusion(b,qc.Context(np.empty((0,4)),[b])), [])
        # Test a rotated scene and box.
        partial[:,:2]=partial[:,:2] @ np.array([[0,1],[-1,0]])
        rot=box(y=15.,yaw=math.pi/2)
        self.assertEqual(qc.rule_occlusion(rot,qc.Context(partial,[rot])), ['E8'])

    def test_ray_intervals(self):
        b=box(x=15.)
        valid,entry,exit=qc._ray_box_intervals(b,np.array([[1.,0.,0.],[0.,1.,0.],[-1.,0.,0.]]))
        self.assertEqual(valid.tolist(),[True,False,False])
        self.assertAlmostEqual(entry[0],12.8)
        self.assertAlmostEqual(exit[0],17.2)

    def test_hedge_continuation(self):
        b = box()
        # Long, narrow vertical surface continuing beyond both box ends.
        hedge = np.array([(x, 0.1, z, 1.) for x in np.linspace(-4,4,81)
                          for z in np.linspace(.2,1.4,5)])
        self.assertEqual(qc.rule_hedge(b, qc.Context(hedge,[b])), ['E6'])
        # Isolated 3D object has no continuation and is not planar.
        obj = np.array([(x,y,z,1.) for x in np.linspace(-2,2,12)
                        for y in np.linspace(-.8,.8,6) for z in np.linspace(.2,1.4,4)])
        self.assertEqual(qc.rule_hedge(b, qc.Context(obj,[b])), [])
        self.assertEqual(qc.rule_hedge(box(cls='Pedestrian'), qc.Context(hedge,[b])), [])
        self.assertEqual(qc.rule_hedge(b, qc.Context(hedge[:5],[b])), [])

    def test_hedge_flatness(self):
        b = box()
        plane = np.array([(x, .1, z, 1.) for x in np.linspace(-2,2,30)
                          for z in np.linspace(.2,1.4,10)])
        self.assertEqual(qc.rule_hedge(b, qc.Context(plane,[b])), ['E6'])

    def test_ego(self):
        b = box()
        ctx = qc.Context(cloud(), [b])
        self.assertEqual(qc.rule_ego(b, ctx), ['E6'])
        self.assertEqual(qc.rule_ego(box(x=2.4), ctx), ['E6'])
        self.assertEqual(qc.rule_ego(box(x=2.6), ctx), [])
        self.assertEqual(qc.rule_ego(box(y=2.0, yaw=math.pi/2), ctx), ['E6'])
        self.assertEqual(qc.rule_ego(box(x=2.0, yaw=math.pi/2), ctx), [])
        self.assertEqual(qc.rule_ego(box(cls='Pedestrian'), ctx), [])

    def test_hedge_degenerate(self):
        b = box()
        pts = np.tile([0., 0., .8, 1.], (150, 1))
        with np.errstate(divide='raise', invalid='raise'):
            self.assertEqual(qc.rule_hedge(b, qc.Context(pts, [b])), [])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); d=p/'sequence_01'/'lidar'; d.mkdir(parents=True)
            cloud().astype('<f4').tofile(d/'000.bin')
            snap=p/'snapshot.csv'; out=p/'flags.csv'
            with snap.open('w',newline='') as f:
                w=csv.DictWriter(f,fieldnames=qc.FIELDS); w.writeheader()
                for b in (box(),box(id='2',x=.1),box(id='3',x=51)):
                    r={k:b[k] for k in qc.FIELDS if k in b}; r.update({'class':b['cls'],'occluded':int(b['occluded'])}); w.writerow(r)
            result=subprocess.run([sys.executable,str(Path(qc.__file__).resolve()),str(snap),'--data-vf',str(p),'--out',str(out)],capture_output=True,text=True,check=True)
            self.assertEqual(json.loads(result.stderr)['cuboid'],2)
            with out.open() as f:
                reader=csv.DictReader(f); self.assertEqual(reader.fieldnames,['frame','box_id','ma_loi','luat']); rows=list(reader)
            self.assertEqual({r['box_id'] for r in rows if r['luat']=='R_DUPLICATE'},{'1','2'})
            self.assertEqual({r['box_id'] for r in rows if r['luat']=='R_EGO'},{'1','2'})
            self.assertEqual(len([n for n in vars(qc) if n.startswith('rule_') and callable(getattr(qc,n))]),10)


if __name__=='__main__':
    unittest.main(verbosity=2)
