# python-test
Instructions to run pyton project

## Setup and dependencies ##
open terminal and run commands from project base folder
```bash

  step1 - py -m venv ./.venv

  step2 - .\.venv\Scripts\activate

  step3 - pip install -r .\requirements.txt
  ```

## Run project in local ##
```bash
  uvicorn main:app --reload --port 8000
```


## Run unit test cases ##
```bash
  pytest
  ```


## Swagger doc ##
```bash
  http://localhost:8000/docs
  ```