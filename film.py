'''Idealized conductor/liner geometry and resistance comparison, with SI units.'''
import argparse
from math import isfinite

def resistance_per_um(width_nm,height_nm,liner_nm,conductor_rho,liner_rho):
    params=[width_nm,height_nm,conductor_rho,liner_rho]
    if not all(isfinite(x) and x>0 for x in params):
        raise ValueError('Positive finite dimensions and resistivities are required')
    if not isfinite(liner_nm) or not 0<=liner_nm<min(width_nm/2,height_nm):
        raise ValueError('Liner must leave a nonzero conductor cross section')
    full_nm2=width_nm*height_nm
    core_nm2=(width_nm-2*liner_nm)*(height_nm-liner_nm)
    liner_nm2=full_nm2-core_nm2
    # Current flows along the line: core and liner conductances are parallel.
    resistance=1e-6/(core_nm2*1e-18/conductor_rho+liner_nm2*1e-18/liner_rho)
    reference=1e-6*conductor_rho/(full_nm2*1e-18)
    return {'core_area_nm2':core_nm2,'liner_area_nm2':liner_nm2,'core_area_fraction':core_nm2/full_nm2,
            'ideal_resistance_ohm_per_um':resistance,'unlined_resistance_ohm_per_um':reference}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--width',type=float,default=30)
    p.add_argument('--height',type=float,default=40)
    p.add_argument('--liner',type=float,default=2)
    p.add_argument('--conductor-rho',type=float,default=2e-8,help='Ohm meters; illustrative assumption')
    p.add_argument('--liner-rho',type=float,default=1e-7,help='Ohm meters; illustrative assumption')
    a=p.parse_args()
    for k,v in resistance_per_um(a.width,a.height,a.liner,a.conductor_rho,a.liner_rho).items():
        print(f'{k}: {v:.5g}')

if __name__=='__main__':
    main()
