################################################################################
#
# Setup:
#   1) Create a virtual environment.
#        python -m venv .venv
#
#   2) Activate the virtual environment.
#        On Windows in PowerShell:
#          .\.venv\Scripts\activate
#        On Linux:
#          source ./.venv/bin/activate
#
#   3) Install dependencies:
#        pip install -r requirements.txt
#
#
# Running:
#   uvicorn main:app --host 0.0.0.0 --port 9122
#
#
# For adding a dependency:
#   pip install x
#   pip freeze > requirements.txt
#
################################################################################


from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, world!"}
