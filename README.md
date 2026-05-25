# tool_action_tracker
行動記録を簡単に行うもの

## 使い方

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

`.env` の `TRACKER_KEY` を任意の秘密キーに変更します。

```env
TRACKER_KEY=your-secret-key
CSV_FILE_PATH=actions.csv
```

起動:

```powershell
uvicorn main:app --reload
```

記録:

```text
http://127.0.0.1:8000/track?key=your-secret-key&category=test&contents=hello
```

キーが一致した場合、CSV に以下の形式で追記されます。

```csv
datetime,category,contents
2026/05/25 12:34:56,test,hello
```
