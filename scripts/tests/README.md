<div align="center">

<img src="banner.svg" alt="Tests" width="900"/>

# Tests

**Regression tests for the list pipeline, the publishing scripts and the workflows**


<p align="center">
<img src="https://img.shields.io/badge/tests-9_suites-c52237?style=for-the-badge" alt="tests"/>
<img src="https://img.shields.io/badge/runner-unittest_%7C_pytest-252532?style=for-the-badge" alt="runner"/>
</p>


<p align="center">
<a href="https://github.com/phishdestroy/destroylist"><img src="https://img.shields.io/badge/destroylist-source-c52237?style=flat-square&logo=github" alt="Destroylist"/></a>
<a href="https://phishdestroy.github.io/destroylist/scripts/"><img src="https://img.shields.io/badge/community_site-252532?style=flat-square" alt="Site"/></a>
</p>

</div>

---

## Suites

| File | Covers |
|:-----|:-------|
| `test_allowlist_pattern_guard.py` | `scripts/allowlist_pattern_guard.py` and the allowlist guard workflow |
| `test_build_dist.py` | `scripts/build_dist.py`: feed selection, `hotlist.json`, checksums in `meta.json`, reproducible output |
| `test_calculate_stats.py` | `scripts/calculate_stats.py`: daily and period badges built from real Git additions |
| `test_community_refresh.py` | Community refresh cadence and behaviour during partial or total upstream outages |
| `test_false_positive_cleanup.py` | Removal of false positives from every published list, archive and daily diff |
| `test_generate_stix.py` | `scripts/generate_stix.py`: stable indicator ids, revocation of allowlisted domains |
| `test_purge_workflow_race.py` | The purge workflow under concurrent pushes |
| `test_removal_records.py` | `allow/removals.json`: exact host scope, provenance and fail-closed publishing |
| `test_url_scope.py` | URL vs domain entries, public-suffix guard and adblock / DNS format output |

## Run

Run from the repository root:

```bash
pip install -r scripts/requirements.txt pytest
python -m pytest scripts/tests
```
