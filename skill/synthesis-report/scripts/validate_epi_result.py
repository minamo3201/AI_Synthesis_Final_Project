#!/usr/bin/env python3
"""Verify saved MPBPWIN JSON against its metadata and SHA-256 without network access."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--response',type=Path,default=Path('results/epi_suite_metoprolol/raw_response.json'))
    ap.add_argument('--metadata',type=Path,default=Path('results/epi_suite_metoprolol/metadata.json'))
    ap.add_argument('--service-info',type=Path,default=Path('results/epi_suite_metoprolol/service_info.json'))
    a=ap.parse_args()
    raw_bytes=a.response.read_bytes(); raw=json.loads(raw_bytes); meta=json.loads(a.metadata.read_text(encoding='utf-8')); service=json.loads(a.service_info.read_text(encoding='utf-8'))
    checks={
        'sha256_matches':hashlib.sha256(raw_bytes).hexdigest()==meta['response_sha256'],
        'http_status_200':meta['http_status']==200,
        'mpbpwin_source':raw['meltingPoint']['selectedValue']['source']=='module:mpbpvp' and raw['boilingPoint']['selectedValue']['source']=='module:mpbpvp',
        'mp_matches_metadata':raw['meltingPoint']['selectedValue']['value']==meta['selected_melting_point_c'],
        'bp_matches_metadata':raw['boilingPoint']['selectedValue']['value']==meta['selected_boiling_point_c'],
        'vp_matches_metadata':raw['vaporPressure']['selectedValue']['value']==meta['selected_vapor_pressure_mmhg_at_25c'],
        'all_values_estimated':all(v['selectedValue']['valueType']=='ESTIMATED' for v in (raw['meltingPoint'],raw['boilingPoint'],raw['vaporPressure'])),
        'service_degraded_caveat_recorded':service['service_status']=='degraded' and service['health']['requestHandling']['estimationAvailable'] is True,
    }
    result={'status':'success' if all(checks.values()) else 'failed','checks':checks,'interpretation':'verifies saved estimate identity/metadata only; does not validate scientific accuracy'}
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 0 if all(checks.values()) else 1
if __name__=='__main__': raise SystemExit(main())
