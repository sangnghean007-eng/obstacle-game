#!/bin/bash
# ht.sh out.png who:exp ... : sculpt the heads and look at them from three sides
PY=${PY:-/tmp/w/v/bin/python}; for a in "${@:2}"; do $PY head.py /tmp/w/h $a & done; wait; $PY headtest.py $1 /tmp/w/h "${@:2}" 2>&1 | grep -i "error\|Trace" ; true
