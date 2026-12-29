# FastAPI project

[繁體中文](README.zh-TW.md)

A small [FastAPI](https://fastapi.tiangolo.com/) project to start from. It has a health check, an example endpoint,
tests and a Dockerfile. It runs as it is: there is nothing to fill in first.

## Run it

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python 3.14 if you do not have it.

```bash
uv sync
uv run uvicorn app.main:app --reload
```

- <http://127.0.0.1:8000/hello?name=Amy>: the example endpoint
- <http://127.0.0.1:8000/health>: the health check
- <http://127.0.0.1:8000/docs>: the API's documentation, made from the code

## Develop

| To | Do |
|---|---|
| Add an endpoint | Edit `app/main.py`; `hello` is only an example |
| Run the tests | `uv run pytest` |
| Add a package | `uv add <package>`, then commit `pyproject.toml` and `uv.lock` |

## Run it in a container

```bash
docker build -t fastapi-app .
docker run --rm -p 8000:8000 fastapi-app
```

The container does not run as root. Its health check calls `/health`, so change the `Dockerfile` if you move that
endpoint.

## CI/CD on III DevOps

This template needs III DevOps 0.5.0 or newer. On an older one the pipeline cannot start: remove the line with
`plugin-ci` from `.gitlab-ci.yml`.

| File | What it is for |
|---|---|
| `.jobs/test.gitlab-ci.yml` | Runs the tests on every push. Add your own jobs in `.jobs/` too |
| `.gitlab-ci.yml` | Brings in the jobs of the platform and its scans. **Reset GitLab CI** puts it back to the platform's version |
| `iiidevops/` | Belongs to the platform; leave it in place |

Scans such as SonarQube and Semgrep are switched on under **Pipeline Settings** on the platform, not in these
files.

The tests start together with the scans, and your build and deploy jobs come after them. **When a test fails, nothing is
built or deployed.** From III DevOps 0.6.0 on, a scan that goes wrong is only a warning. In earlier versions some of
them stop the pipeline, and nothing is built or deployed.

The SonarQube scan is the exception: it waits for the tests and reads their coverage, so it does not run when a test
fails. It finds them by the job's name, so keep `sonarqube::coverage`. The job also runs without that scan. Before III
DevOps 0.6.0, the scan does not wait and shows 0% coverage.

## License

The template is under the [MIT License](LICENSE); how to license the code you add is up to you.
