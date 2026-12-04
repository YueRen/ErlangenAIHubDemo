# Demo: turning python scripts into a proper python package

## Step 0.a: Get a github account (or gitlab or codeberg)

## Step 0.b: Install `uv`

## Step 1: Initialize the git repository

Create a new git repository on github and clone it locally.  Make sure to:
1. name it after the desired name of your package, e.g., `ErlangenAIHubDemo`.
2. pick an appropriate license, e.g., `MIT`.

## Step 2: Initialize the python project

Run `uv init` in the main folder of the git repository (`ErlangenAIHubDemo` in my case).  It creates:
- `pyproject.toml`
- `src/erlangenaihubdemo/__init__.py`

## Step 3: Add your python files

Add your python files to `src/erlangenaihubdemo/`.  In my case, it is `src/erlangenaihubdemo/foo.py`.

```python
def random_number_generator():
    return 4 # chosen by fair dice roll, guaranteed to be random.
```


## Step 4: Declare dependencies of your python files

If your project depends on `numpy`, simply run `uv add numpy` in the main folder.  To remove an accidental dependency, run `uv remove numpy`.  This also generates a `uv.lock` file.

## Step 5: Try out your package.

Start python via `uv run python` in the main folder and try out the following two lines:

```python
from erlangenaihubdemo.foo import random_number_generator
random_number_generator()
```

## Step 6: Add tests

Add `pytest` as a development dependency (it won't become a dependency of your package):

```
uv add --dev pytest
```

Create a folder `tests/` in the main folder and add a file `tests/test_foo.py`:

```python
from erlangenaihubdemo.foo import random_number_generator

def test_random_number_generator():
    x = random_number_generator()
    assert x == 4
```

**WARNING**: test files must be in the `tests` folder and start with `test_`

Run the tests from the main folder (the `-v` flag makes the output more verbose and can be omitted):

```
uv run pytest -v
```

## Step 7: Set up CI

Create the file `.github/workflows/tests.yml`:

```yaml
name: tests

on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.14"]
    steps:
      - uses: actions/checkout@v5
      - uses: astral-sh/setup-uv@v7
        with:
          python-version: ${{ matrix.python-version }}
      - run: uv sync --locked --dev
      - run: uv run pytest
```

## Step 8: Set up code coverage

The goals of code coverage are:
1. Ensure current code is well tested.
2. Ensure future changes are well tested.

Code coverage requires `pytest-cov`, and checking the coverage of only the changed lines in a pull request requires `diff-cover`. Install both via
```bash
uv add --dev pytest-cov diff-cover
```

and incorporate it into your CI by replacing the `steps` with:
```yaml
    steps:
      - uses: actions/checkout@v5
        with:
          fetch-depth: 0          # full history, so diff-cover can see the base branch
      - uses: astral-sh/setup-uv@v7
        with:
          python-version: ${{ matrix.python-version }}
      - run: uv sync --locked --dev
      - run: uv run pytest -v --cov=erlangenaihubdemo --cov-report=xml
      - if: github.event_name == 'pull_request'
        run: uv run diff-cover coverage.xml --compare-branch=origin/${{ github.base_ref }} --fail-under=100
```

Note that `--cov=erlangenaihubdemo` is required: without it `pytest-cov` measures nothing and no `coverage.xml` is written.

Check the `Run uv run pytest -v --cov=erlangenaihubdemo --cov-report=xml` step in GitHub actions. On a pull request, the `diff-cover` step fails if any new or changed line is not covered by a test.

To generate a local coverage report: run `uv run pytest --cov=src/erlangenaihubdemo --cov-report=html` creating a file `htmlcov/index.html`. 
