#!/usr/bin/env python3
"""Independent integral checks on the accepted native cylindrical-wall solution.

Uses only this case's complete, quiescent CSV/Exodus outputs. No old wall
observer, CFD field, solver call, coordinate fitting or tolerance modification.
"""
import csv
import fcntl
import hashlib
import importlib
import io
import json
import math
import os
from pathlib import Path
import re
import stat
import sys

P=Path(__file__).resolve().parent
OLD=Path('/scratch/09748/andresfierro231/projects_scratch/Trident/andrew_WorkSpace/trident_modeling_initiative/runs/2026-12-07_SAM-PAR-010_restart_and_convergence')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def atomic_json(path,value):
    temp=path.with_name(path.name+'.tmp')
    temp.write_text(json.dumps(value,indent=2)+'\n')
    temp.replace(path)


def read_stable(path,cap):
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
    try:
        st=os.fstat(fd)
        assert stat.S_ISREG(st.st_mode) and 0<st.st_size<=cap and st.st_uid==os.getuid()
        data=os.read(fd,st.st_size+1)
        assert len(data)==st.st_size
        st2=os.fstat(fd)
        assert (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)==(st2.st_dev,st2.st_ino,st2.st_size,st2.st_mtime_ns)
        return data
    finally:
        os.close(fd)


def main():
    assert sys.flags.no_user_site==1
    attempt='campaign'
    out=Path(sys.argv[1]).resolve()
    cpu=int(os.environ['TRIDENT_WORKER_CPU'])
    done=json.loads((out/'completion.json').read_text())
    assert done['native_process_accepted'] and done['cleanup_verified']
    schema=json.loads((out/'EXODUS_SCHEMA.json').read_text())
    expected=json.loads((OLD/'execution/io_origin_witness_execution_02_no_user_site/receiving_01/result.json').read_text())['rows']
    def origins():
        rows=[]
        for r in expected:
            module=importlib.import_module(r['module'])
            file=Path(module.__file__).resolve()
            assert str(file)==r['expected_origin']==str(Path(module.__spec__.origin).resolve())
            digest=sha(file.read_bytes())
            assert digest==r['expected_sha256']
            rows.append(dict(module=r['module'],file=str(file),sha256=digest))
        return rows
    lock=open('/tmp/trident-'+os.environ['SLURM_JOB_ID']+'-analysis-cpu'+str(cpu)+'.lock','a+')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    os.sched_setaffinity(0,{cpu})
    before=origins()
    import numpy as np
    from scipy.io import netcdf_file
    data=read_stable(out/'native/sam.e',128*1024**2)
    csv_data=read_stable(out/'native/sam.csv',16*1024**2)
    assert sha(data)==schema['artifact_sha256']
    translation=json.loads((out/'MODEL_TRANSLATION.json').read_text())
    audit=json.loads((out/'DIMENSIONS_AND_RESISTANCE.json').read_text())
    by_name={x['name']:x for x in audit['patches']}
    assert sha((out/'input.i').read_bytes())==done['input_sha256']
    row={k:float(v) for k,v in list(csv.DictReader(io.StringIO(csv_data.decode())))[-1].items()}
    case_input=(out/'input.i').read_text()
    quad=re.search(r'\[Quadrature\]\s*\n\s*type\s*=\s*(\w+)',case_input)[1]
    assert quad in ('GAUSS','TRAP')
    eos=re.search(r'^\[EOS\]\n.*?^\[\]\n',case_input,re.M|re.S)[0]
    table=lambda key:np.array([float(x) for x in re.search(r'\b'+key+r"\s*=\s*'([^']+)'",eos)[1].split()])
    temperatures,mus=table('temperature'),table('mu')
    assert np.allclose(table('cp'),1423.47,rtol=0,atol=1e-12)
    cp=1423.47
    decode=lambda a:[bytes(x).decode().rstrip('\x00 ') for x in np.asarray(a)]
    sections=[]
    native_profiles=[]
    all_fluid_temperatures=[]
    all_reynolds=[]
    all_nodal_masses=[]
    all_films=[]
    with netcdf_file(io.BytesIO(data),mode='r',mmap=False,maskandscale=False) as f:
        assert tuple(f.variables['time_whole'].data)==(0.,1.)
        names=decode(f.variables['eb_names'].data)
        side_names=decode(f.variables['ss_names'].data)
        nodal_names=decode(f.variables['name_nod_var'].data)
        xyz=np.column_stack([np.asarray(f.variables[k].data).copy() for k in ('coordx','coordy','coordz')])
        field_keys=['temperature','velocity','pressure','rho','T_solid','Tw','heat_transfer_coefficient']
        field_keys += [s['endcap_source_variable'] for s in translation['sections'] if 'endcap_source_variable' in s]
        fields={key:np.asarray(f.variables[f'vals_nod_var{nodal_names.index(key)+1}'].data[-1]).copy()
                for key in field_keys}
        connectivity=[np.asarray(f.variables[f'connect{i+1}'].data).copy().astype(int)-1 for i in range(len(names))]
        assert all(c.ndim==2 and c.shape[1]==2 for c in connectivity)
        solid_nodes=np.unique(np.concatenate([c.ravel() for c,name in zip(connectivity,names) if ':solid:' in name]))
        solid_temperatures=fields['T_solid'][solid_nodes]
        assert np.all(np.isfinite(solid_temperatures)) and min(solid_temperatures)>=250 and max(solid_temperatures)<=900
        offsets=np.cumsum([0]+[len(c) for c in connectivity])
        # Exact integral of a product of linearly interpolated nodal fields.
        def product_integral(stations,*values):
            result=0.
            for i,dx in enumerate(np.diff(stations)):
                assert dx>0
                for w in ((0.,1.) if quad=='TRAP' else (.5-.5/math.sqrt(3),.5+.5/math.sqrt(3))):
                    result+=.5*dx*math.prod((1-w)*v[i]+w*v[i+1] for v in values)
            return result
        for s in translation['sections']:
            name=s['name']
            c=connectivity[names.index(name)]
            nodes=np.unique(c)
            axis=np.array(s['orientation'])
            projections=(xyz[nodes]-np.array(s['position_m']))@axis
            order=np.argsort(projections)
            nodes,stations=nodes[order],projections[order]
            assert len(nodes)==s['n_elems']+1
            assert np.allclose(stations,np.linspace(0,s['length_m'],len(nodes)),rtol=0,atol=1e-9)
            T,V,RHO=(fields[key][nodes] for key in ('temperature','velocity','rho'))
            assert np.all(np.isfinite(T)) and np.min(T)>=420 and np.max(T)<=695
            assert np.all(np.isfinite(fields['pressure'][nodes])) and min(fields['pressure'][nodes])>0
            assert np.allclose(RHO,2293.6-.7497*T,rtol=1e-10,atol=1e-7)
            mass=RHO*s['area_m2']*V
            reynolds=abs(RHO*V*s['diameter_m']/np.interp(T,temperatures,mus))
            all_fluid_temperatures.extend(T.tolist())
            all_reynolds.extend(reynolds.tolist())
            all_nodal_masses.extend(mass.tolist())
            assert abs(T[0]-row[name+'_temperature_in'])<1e-8
            assert abs(T[-1]-row[name+'_temperature_out'])<1e-8
            sensible_gain=cp*(mass[-1]*(T[-1]-298.15)-mass[0]*(T[0]-298.15))
            r=dict(name=name,temperature_min_K=float(min(T)),temperature_max_K=float(max(T)),
                mass_in_kg_s=float(mass[0]),mass_out_kg_s=float(mass[-1]),
                sensible_advective_gain_W=float(sensible_gain),
                solid_source_W=s['power_solid_W'],cooler_W=s['prescribed_cooler_W'])
            cap=0.
            if 'endcap_source_variable' in s:
                coeff=s['endcap_convection_UA_W_K']/(s['area_m2']*s['length_m'])
                expected_cap=-coeff*(T-s['endcap_ambient_K'])
                assert np.allclose(fields[s['endcap_source_variable']][nodes],expected_cap,rtol=1e-8,atol=1e-6)
                cap=s['endcap_convection_UA_W_K']/s['length_m']*product_integral(stations,T-s['endcap_ambient_K'])
            r['direct_endcap_heat_out_W']=float(cap)
            inner_wall_T=None
            exterior_T=None
            if s['layer_model']!='none':
                boundary=f'{name}:solid:outer_wall'
                side_id=side_names.index(boundary)+1
                elements=np.asarray(f.variables[f'elem_ss{side_id}'].data).astype(int)-1
                sides=np.asarray(f.variables[f'side_ss{side_id}'].data).astype(int)-1
                assert set(sides).issubset({0,1})
                outer=[]
                for element,side in zip(elements,sides):
                    block=int(np.searchsorted(offsets[1:],element,side='right'))
                    assert names[block].startswith(name+':solid:')
                    outer.append(int(connectivity[block][element-offsets[block],side]))
                outer=np.array(outer)
                assert len(outer)==len(set(outer))==len(nodes)
                outer_s=(xyz[outer]-np.array(s['position_m']))@axis
                order=np.argsort(outer_s)
                outer,outer_s=outer[order],outer_s[order]
                # A visualization translation does not affect an integral, but
                # spacing/coverage must exactly match the native axial mesh.
                assert np.allclose(np.diff(outer_s),np.diff(stations),rtol=0,atol=1e-9)
                assert np.ptp(outer_s)-s['length_m']<1e-9
                outer_T=fields['T_solid'][outer]
                assert np.all(np.isfinite(outer_T))
                p=by_name[s['actual_primary_wall_patch']]
                radius=p['overall_outer_diameter_m']/2
                q_convection=s['native_h_amb_W_m2K']*2*math.pi*radius*product_integral(stations,outer_T-p['ambient_K'])
                q_radiation=0.
                if s.get('radiation_mode')=='NONLINEAR_NATIVE_T4':
                    # dim_wall=1: separate radial columns at axial nodes.
                    # Integrate their nodal flux, not the fourth power of an
                    # independently interpolated axial temperature profile.
                    q_radiation=s['radiation_outer_area_m2']/s['length_m']*s['radiation_emissivity']*5.670374419e-8*product_integral(stations,outer_T**4-p['radiation_surroundings_K']**4)
                q_ambient=q_convection+q_radiation
                htc=fields['heat_transfer_coefficient'][nodes]
                Tw=fields['Tw'][nodes]
                inner_wall_T=Tw.tolist()
                exterior_T=outer_T.tolist()
                assert np.all(np.isfinite(htc)) and min(htc)>0 and np.all(np.isfinite(Tw))
                all_films.extend(htc.tolist())
                q_fluid=math.pi*s['diameter_m']*product_integral(stations,htc,Tw-T)
                r.update(outer_temperature_min_K=float(min(outer_T)),outer_temperature_max_K=float(max(outer_T)),
                    outer_temperature_mean_K=float(product_integral(stations,outer_T)/s['length_m']),
                    exterior_heat_W=float(q_ambient),wall_to_fluid_W=float(q_fluid),
                    exterior_convection_W=float(q_convection),exterior_radiation_W=float(q_radiation),
                    solid_balance_residual_W=float(s['power_solid_W']-q_ambient-q_fluid),
                    sensible_fluid_balance_residual_W=float(sensible_gain-q_fluid-s['prescribed_cooler_W']+cap))
            else:
                r.update(exterior_heat_W=0.,wall_to_fluid_W=0.,solid_balance_residual_W=0.,
                    sensible_fluid_balance_residual_W=float(sensible_gain-s['prescribed_cooler_W']+cap))
            pressure=fields['pressure'][nodes]
            friction_scale=float(re.search(r'^\s*SC_WF\s*=\s*([0-9.eE+-]+)',case_input,re.M)[1])
            gravity=friction=accel=0.
            for ii,dx in enumerate(np.diff(stations)):
                for w in ((0.,1.) if quad=='TRAP' else (.5-.5/math.sqrt(3),.5+.5/math.sqrt(3))):
                    tq=(1-w)*T[ii]+w*T[ii+1];uq=(1-w)*V[ii]+w*V[ii+1]
                    density=2293.6-.7497*tq;mu=float(np.interp(tq,temperatures,mus))
                    gravity+=.5*dx*density*(-9.81*s['orientation'][2])
                    friction+=.5*dx*32*mu*uq/s['diameter_m']**2*friction_scale
                    accel+=.5*density*uq*(V[ii+1]-V[ii])
            dp=float(pressure[0]-pressure[-1])
            native_profiles.append(dict(name=name,source_cells=s['source_cells'],position_m=s['position_m'],orientation=s['orientation'],diameter_m=s['diameter_m'],area_m2=s['area_m2'],s_m=stations.tolist(),local_axial_m=stations.tolist(),temperature_K=T.tolist(),temperature=T.tolist(),pressure_Pa=pressure.tolist(),pressure=pressure.tolist(),velocity_m_s=V.tolist(),velocity=V.tolist(),mass_kg_s=mass.tolist(),mass_magnitude=abs(mass).tolist(),inner_wall_temperature_K=inner_wall_T,outer_wall_temperature_K=exterior_T,pressure_budget=dict(pressure_drop_Pa=dp,gravity_along_flow_Pa=gravity,selected_effective_wall_pressure_Pa=friction,advective_pressure_Pa=accel,equation_residual_Pa=dp+gravity-friction-accel),heat_budget=r))
            sections.append(r)
    # Independent positivity/dimension/limiting-state checks on the integration.
    assert abs(product_integral(np.array([0.,2.]),np.array([3.,3.]))-6)<1e-12
    expected_product=4. if quad=='TRAP' else 8/3
    assert abs(product_integral(np.array([0.,2.]),np.array([0.,2.]),np.array([0.,2.]))-expected_product)<1e-12
    after=origins()
    assert after==before
    assert sha(read_stable(out/'native/sam.e',128*1024**2))==sha(data)
    assert sha(read_stable(out/'native/sam.csv',16*1024**2))==sha(csv_data)
    mass_spread=(max(all_nodal_masses)-min(all_nodal_masses))/abs(sum(all_nodal_masses)/len(all_nodal_masses))
    source=sum(s['solid_source_W'] for s in sections)
    cooler=sum(s['cooler_W'] for s in sections)
    ambient=sum(s['exterior_heat_W'] for s in sections)
    cap_total=sum(s['direct_endcap_heat_out_W'] for s in sections)
    wall_fluid=sum(s['wall_to_fluid_W'] for s in sections)
    residual=source+cooler-ambient-cap_total
    result=dict(status='INDEPENDENT_NATIVE_BALANCES_EVALUATED',
        receiver_source_sha256=sha(Path(__file__).read_bytes()),
        actual_case=str(out/'CASE_RECORD.md'),input_sha256=done['input_sha256'],
        artifact_sha256=sha(data),csv_sha256=sha(csv_data),IO_before=before,IO_after=after,
        artifact_identity_role=schema['identity_role'],artifact_first_late_equal=True,
        steady_event_index=1,steady_event_tag=1.,event_tag_is_simulated_seconds=False,
        actual_case_quadrature=quad,
        fluid_temperature_range_K=[min(all_fluid_temperatures),max(all_fluid_temperatures)],
        Reynolds_range=[min(all_reynolds),max(all_reynolds)],mass_relative_spread=mass_spread,
        solid_temperature_range_K=[float(min(solid_temperatures)),float(max(solid_temperatures))],
        native_bulk_film_range_W_m2K=[min(all_films),max(all_films)],
        laminar_gate=max(all_reynolds)<2300,fluid_temperature_domain_gate=True,pressure_positive_gate=True,
        specified_solid_power_W=source,specified_cooler_W=cooler,exterior_heat_W=ambient+cap_total,
        solid_exterior_heat_W=ambient,direct_endcap_heat_out_W=cap_total,
        wall_to_fluid_W=wall_fluid,global_reduced_thermal_residual_W=residual,
        solid_total_residual_W=source-ambient-wall_fluid,
        fluid_reduced_sensible_total_residual_W=wall_fluid+cooler-cap_total,
        max_section_solid_residual_W=max(abs(s['solid_balance_residual_W']) for s in sections),
        mass_gate=mass_spread<=1e-6,global_reduced_heat_gate=abs(residual)<=.01,
        solid_heat_gate=max(abs(s['solid_balance_residual_W']) for s in sections)<=.01,
        sections=sections,CFD_match_accepted=False,physical_validation=False,
        limits=['Reduced sensible-energy checks are not proof of native full h/e or CFD enthalpy/pressure-work equivalence.',
                'Radiation treatment is recorded per section; native local layer temperature conductivity differs from CFD common mean.',
                'Equivalent conductivity factors preserve common-temperature resistance, not all nonlinear wall behavior.',
                'Circular/chord geometry, source distribution and incomplete CFD observation support remain limits.'])
    # Keep the principal scientific ledger even if an optional comparison
    # discovers a missing mapping/provenance dependency afterwards.
    atomic_json(out/'BALANCES.json',result)
    atomic_json(out/'OBSERVABLES.json',dict(status='NATIVE_NODE_AND_BUDGET_OBSERVATIONS_NO_CFD_TARGET_ACCESS',input_sha256=done['input_sha256'],artifact_sha256=sha(data),case=str(out/'CASE_RECORD.md'),profiles={x['name']:x for x in native_profiles},component_quantities={x['name']:{**x['heat_budget'],**x['pressure_budget']} for x in native_profiles},scalars=dict(mass_magnitude=abs(sum(all_nodal_masses)/len(all_nodal_masses))),mass_magnitude_kg_s=abs(sum(all_nodal_masses)/len(all_nodal_masses)),limits='Native uniform1D and wall-node values; matching a CFD operator requires separate explicit support/weight mapping.'))
    result['conditional_CFD_comparison_saved']=False
    result['target_access_policy']='No CFD targets are loaded by this conservation receiver.'
    atomic_json(out/'BALANCES.json',result)
    print(json.dumps({k:result[k] for k in ('status','fluid_temperature_range_K','Reynolds_range','mass_relative_spread','specified_solid_power_W','specified_cooler_W','exterior_heat_W','global_reduced_thermal_residual_W','solid_total_residual_W','fluid_reduced_sensible_total_residual_W','max_section_solid_residual_W','mass_gate','global_reduced_heat_gate','solid_heat_gate')}))
    lock.close()


if __name__=='__main__':
    main()
