# FastAPI 專案

[English](README.md)

一個可以直接開始開發的 [FastAPI](https://fastapi.tiangolo.com/) 小專案，包含健康檢查、示範端點、測試與 Dockerfile。
建立後就能執行，不需要先填任何設定。

## 執行

需要先安裝 [uv](https://docs.astral.sh/uv/getting-started/installation/)。沒有 Python 3.14 時，uv 會自動安裝。

```bash
uv sync
uv run uvicorn app.main:app --reload
```

- <http://127.0.0.1:8000/hello?name=Amy>：示範端點
- <http://127.0.0.1:8000/health>：健康檢查
- <http://127.0.0.1:8000/docs>：由程式自動產生的 API 文件

## 開發

| 想做的事 | 做法 |
|---|---|
| 新增端點 | 修改 `app/main.py`，`hello` 只是示範 |
| 執行測試 | `uv run pytest` |
| 新增套件 | `uv add <套件>`，再提交 `pyproject.toml` 與 `uv.lock` |

## 用容器執行

```bash
docker build -t fastapi-app .
docker run --rm -p 8000:8000 fastapi-app
```

容器不使用 root 執行。容器的健康檢查會呼叫 `/health`，要改這個端點的路徑時，請一起修改 `Dockerfile`。

## III DevOps 的 CI/CD

這個範本需要 III DevOps 0.5.0 以上。較舊的版本無法啟動 pipeline，請刪掉 `.gitlab-ci.yml` 裡有 `plugin-ci` 的那一行。

| 檔案 | 用途 |
|---|---|
| `.jobs/test.gitlab-ci.yml` | 每次推送時執行測試。自己的 job 也請放在 `.jobs/` |
| `.gitlab-ci.yml` | 引入平台與各項掃描的 job。使用「**重設 GitLab CI**」會還原成平台的版本 |
| `iiidevops/` | 由平台使用，請保留 |

SonarQube、Semgrep 等掃描請在平台的「**Pipeline 設定**」開啟，不用修改這些檔案。

測試和掃描同時開始，建置與部署的 job 在它們之後才執行。**測試失敗時，不會建置，也不會部署**。從 III DevOps 0.6.0
起，掃描出錯只會顯示警告；更早的版本，有些掃描出錯會讓 pipeline 停下來，不會建置，也不會部署。

只有 SonarQube 掃描會等測試跑完，並讀取測試的覆蓋率，所以測試失敗時不會掃描。它用名稱尋找測試的 job，請保留
`sonarqube::coverage` 這個名稱。沒有開啟 SonarQube 時，這個 job 照樣執行。III DevOps 0.6.0 之前的版本，掃描不會等測試，覆蓋率會是 0%。

## 授權

範本採用 [MIT 授權](LICENSE)；您自己加上的程式要用什麼授權，由您決定。
