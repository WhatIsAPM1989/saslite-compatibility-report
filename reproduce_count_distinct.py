"""Reproduce a COUNT(DISTINCT ...) correctness issue in SASLite 0.4.1."""

from saslite import SasInterpreter


PROGRAM = """
data work.x;
  input grp $ id $;
  datalines;
A 1
A 2
A 2
;
run;

proc sql;
  create table work.c as
  select grp, count(distinct id) as cnt
  from work.x
  group by grp;
quit;
"""


interpreter = SasInterpreter()
result = interpreter.execute(PROGRAM)
assert result.success

output = interpreter.get_dataset("WORK", "C")
print("columns:", list(output.columns))
print("rows:", output.to_dict("records"))

expected_columns = ["grp", "cnt"]
expected_rows = [{"grp": "A", "cnt": 2}]

assert list(output.columns) == expected_columns
assert output.to_dict("records") == expected_rows
