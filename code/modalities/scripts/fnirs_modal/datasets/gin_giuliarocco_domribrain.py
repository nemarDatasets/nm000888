"""nm000888 / gin_giuliarocco_domribrain (DOMRIBrain, calibrated fMRI with concurrent fNIRS and respiratory gas monitoring):
the release is BIDS; its physiological recordings are sub-<nn>/func/sub-<nn>_task-<breathhold|visual>_physio.tsv.gz + .json
(expired CO2 and O2, 100 Hz, StartTime relative to the first scanner volume trigger of the fMRI run). They are plain git files
of the GIN repository (not annexed); the local copy is checked byte for byte against the repository archive master.zip
(CRC-32 and size per member) before copying. Copied unchanged under the deposit's labels (sourcedata/subject_map.tsv), in
func/ as released: their StartTime refers to the fMRI run, whose BOLD files are not part of this copy.
"""
from __future__ import annotations

import gzip
import json
import os
import re
import shutil
import zipfile
import zlib

from .common import summarise_kind, write_deposit_report

RX = re.compile(r'^sub-(\d+)_task-([A-Za-z0-9]+)_physio\.(tsv\.gz|json)$')


def convert(ctx):
    rel = ctx.release
    zf = zipfile.ZipFile(os.path.join(rel, 'master.zip'))
    arch = {i.filename.split('/', 1)[1]: (i.CRC, i.file_size) for i in zf.infolist() if '/' in i.filename}
    found = sorted((d, f) for d in os.listdir(rel) if d.startswith('sub-') and os.path.isdir(os.path.join(rel, d, 'func'))
                   for f in os.listdir(os.path.join(rel, d, 'func')) if RX.match(f))
    ctx.report['source_files'] = len(found)
    checked = 0
    for d, f in found:
        if not f.endswith('.tsv.gz'):
            continue
        code, task, _ = RX.match(f).groups()
        sub = ctx.submap.get(code)
        if sub is None:
            ctx.report['skipped'].append({'source': f'{d}/func/{f}', 'reason': 'subject not in the deposit'})
            continue
        if not any(r['sub'] == sub and r['task'] == task for r in ctx.runs):
            ctx.report['skipped'].append({'source': f'{d}/func/{f}', 'reason': 'no fNIRS recording of this task in the deposit'})
            continue
        src_gz = os.path.join(rel, d, 'func', f)
        src_js = src_gz[:-len('.tsv.gz')] + '.json'
        for p in (src_gz, src_js):
            b = open(p, 'rb').read()
            key = os.path.relpath(p, rel)
            if arch.get(key) != (zlib.crc32(b) & 0xffffffff, len(b)):
                raise ValueError(f'{key}: local copy differs from the GIN repository archive')
            checked += 1
        side = json.load(open(src_js))
        with gzip.open(src_gz, 'rt') as fh:
            n = 0
            for line in fh:
                if len(line.rstrip('\n').split('\t')) != len(side['Columns']):
                    raise ValueError(f'{f}: row {n} column count')
                n += 1
        out = os.path.join(ctx.tree, f'sub-{sub}', 'func')
        os.makedirs(out, exist_ok=True)
        stem = f'sub-{sub}_task-{task}_physio'
        shutil.copyfile(src_gz, os.path.join(out, stem + '.tsv.gz'))
        shutil.copyfile(src_js, os.path.join(out, stem + '.json'))
        r = [x for x in ctx.runs if x['sub'] == sub and x['task'] == task][0]
        ctx.report['items'].append({
            'kind': 'Physiology', 'sub': sub, 'ses': None, 'task': task, 'run': None, 'source': f'{d}/func/{f}',
            'files': [f'sub-{sub}/func/{stem}.tsv.gz', f'sub-{sub}/func/{stem}.json'], 'n_samples': n,
            'sfreq': side['SamplingFrequency'], 'recording': None, 'columns': side['Columns'],
            'channel_types': {c: side.get(c, {}).get('Units', 'n/a') for c in side['Columns']},
            'sync': {'verdict': 'same clock as the fMRI run (StartTime from the scanner volume triggers)',
                     'start_time_s': side.get('StartTime')},
            'nirs': r['snirf'], 'duration_s': round(n / side['SamplingFrequency'], 3), 'note': None})
    ctx.report['archive_checked_files'] = checked
    s = summarise_kind(ctx, 'Physiology')
    ctx.report['summary'] = s
    write_deposit_report(ctx, 'Physiology', {'archive_checked_files': checked})
    cols = sorted({c for i in ctx.report['items'] for c in i['columns']})
    units = sorted({f"{c} {u}" for i in ctx.report['items'] for c, u in i['channel_types'].items()})
    tasks = sorted({i['task'] for i in ctx.report['items']})
    section = f"""## Physiology (added to this copy)

- The release's physiological recordings (respiratory gas monitoring during the scans) were added unchanged: {s['n']} recordings of {s['subjects']} subjects, tasks {', '.join(tasks)}, as sub-*/func/sub-*_task-*_physio.tsv.gz with their json sidecars (columns {', '.join(cols)}; units {', '.join(units)}; {', '.join(str(x) for x in s['sfreqs'])} Hz; {s['hours']} h in total).
- They are plain files of the GIN repository; every copied file equals its member of the repository archive master.zip (CRC-32 and size, {checked} files checked).
- They stay in func/ as released: their StartTime is relative to the first scanner volume trigger of the fMRI run (sidecar TriggerChannelInfo), not to the fNIRS recording. The fMRI files themselves are not part of this copy, and the offset between the fMRI and fNIRS starts is not stated in the release.
"""
    replace = []
    try:
        rd = open(os.path.join(ctx.base, 'README'), encoding='utf-8').read()
        line = next(x for x in rd.split('\n') if x.startswith('- Only the fNIRS part of the release is converted.'))
        if 'physiological recordings (expired CO2/O2), ' in line and rd.count(line) == 1:
            replace = [(line, line.replace('physiological recordings (expired CO2/O2), ', '').rstrip() +
                        " The physiological recordings (expired CO2/O2) are included (section 'Physiology (added to this copy)').")]
    except StopIteration:
        pass
    changes = (f"- Added physiology: the release's expired CO2/O2 recordings ({s['n']} BIDS physio files of {s['subjects']} subjects) "
               "under sub-*/func/, copied unchanged after a byte check against the GIN repository archive; code/modalities/ "
               "(converter and report); README section 'Physiology (added to this copy)'; dataset_description GeneratedBy entry "
               "for the conversion.")
    return {'modalities': ['Physiology'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': None}   # the deposit name already mentions respiratory gas monitoring
