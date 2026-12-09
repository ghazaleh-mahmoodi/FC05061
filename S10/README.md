# FC05061 · Programming Fundamentals · Session 10

| File | Description |
|---|---|
| `FC05061_List_String_Pytest.pptx` | Slides and exercises on lists, strings, and unit testing. |
| `01_List.py` | List traversal, negative indices, and collecting six scores with `append`. |
| `02_avg.py` | Simple and weighted averages, counting scores above 17, finding the highest score, and inserting a value at a given index. |
| `03_string.py` | Removing uppercase and lowercase vowels from a name. |
| `S10.py` and `S10_test.py` | An addition function and a unit test that checks three input pairs. |

## Counting scores above 17

The two loops in `above_17` show alternative ways to traverse the scores. Either loop is sufficient. Running both counts each qualifying score twice.

`return count` belongs **after the loop**, aligned with `for`. A return inside the loop ends the function early. For example, given `[16, 17, 19]`, a return after the first iteration gives `0` before the loop reaches `19`. The correct count is `1` because only `19` is strictly above 17.

## Running the test

From the directory containing both Python files:

```bash
pip install pytest
pytest 
```
or
```bash
python -m pip install pytest
python -m pytest 
```
