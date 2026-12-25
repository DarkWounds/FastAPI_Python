# Learning FastAPI

My first REST API: a small inventory where every item has a name, a price and an optional brand. The data is kept in memory, so it is lost when the server stops.

| Method | Path | What it does |
|---|---|---|
| GET | `/get-item/{item_id}` | Returns an item by id |
| GET | `/get-by-name/{item_name}` | Finds an item by name |
| POST | `/create-item/{item_id}` | Adds an item |
| PUT | `/update-item/{item_id}` | Changes only the fields you send |
| DELETE | `/delete-item?item_id=1` | Deletes an item |

## Run

```bash
pip install fastapi uvicorn
python -m uvicorn working:app --reload
```

Then open http://127.0.0.1:8000/docs to try the requests from the browser.

I used what I learned here in [PID_Simulator](https://github.com/DarkWounds/PID_Simulator).
