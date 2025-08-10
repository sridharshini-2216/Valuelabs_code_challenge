## Objective
To create a new `Inventory` item by using `POST` request method to the `/inventory/` endpoint, as defined in `inventory/views.py` (`InventoryListCreateView`). The `Inventory` model (in `inventory/models.py`) requires the following fields:
- `name`: A string representing the item’s name (e.g., a movie title).
- `type`: The Name of an `InventoryType` (e.g., "Movie").
- `language`: The Name of an `InventoryLanguage` (e.g., "English").
- `tags`: A list of `InventoryTag` IDs (optional, can be empty).
- `metadata`: A JSON object containing `year` (integer), `actors` (list of strings), `imdb_rating` (decimal), and `rotten_tomatoes_rating` (integer).


## Prerequisites
- Ensure Django server is running, else use (`python manage.py runserver`).
- The database must contain at least one `InventoryType` and one `InventoryLanguage` object, as these are required `ForeignKey` fields for `Inventory`.


### Step 1: Understand the API Endpoint
The `POST /inventory/` endpoint is handled by `InventoryListCreateView` in `inventory/views.py`. It accepts a JSON payload with the required fields (`name`, `type`, `language`, `tags`, `metadata`). A successful request returns a `201 Created` response with the created item’s data. An invalid request (e.g., missing fields or invalid `metadata`) returns a `400 Bad Request` response with error details.


### Step 2: Create Required Database Objects
The `Inventory` model requires `type` and `language` fields, which are `ForeignKey` relationships to `InventoryType` and `InventoryLanguage`. Before sending the `POST` request, ensure these objects exist in the database. If it doesn't exist, create them using the Django shell or the API endpoints `POST /inventory/types/` and `POST /inventory/languages/`.

To create them in the Django shell:
1. Open the shell:
   ```bash
   python manage.py shell
   ```
2. Run the following commands:
   ```python
   from interview.inventory.models import InventoryType, InventoryLanguage
   InventoryType.objects.create(name="Movie")  # Creates an InventoryType with id=1
   InventoryLanguage.objects.create(name="English")  # Creates an InventoryLanguage with id=1
   ```
3. Verify the IDs:
   ```python
   InventoryType.objects.all()  # Lists all types and their IDs
   InventoryLanguage.objects.all()  # Lists all languages and their IDs
   ```

If these objects already exist, note their IDs (e.g., `1` for "Movie" and `1` for "English") for use in the request payload.

### Step 3: Send the POST Request
To create an `Inventory` item, send a `POST` request to `http://localhost:8000/inventory/` with a JSON payload containing the required fields. Below are examples using `curl`, Python’s `requests` library or via `POSTMAN`

#### Using `curl`
Execute the following command in a terminal, replacing `type` and `language` Names if different:
```bash
curl -X POST http://localhost:8000/inventory/ \
-H "Content-Type: application/json" \
-d '{
    "name": "Inception",
    "type": "Movie",
    "language": "English",
    "tags": [],
    "metadata": {
        "year": 2010,
        "actors": ["Leonardo DiCaprio", "Joseph Gordon-Levitt"],
        "imdb_rating": 8.8,
        "rotten_tomatoes_rating": 87,
    }
}'
```

#### Using Python (`requests`)
Save the following code as `create_inventory.py` and run it with `python create_inventory.py`:
```python
import requests

url = "http://localhost:8000/inventory/"
data = {
    "name": "Inception",
    "type": "Movie",
    "language": "English",
    "tags": [],
    "metadata": {
        "year": 2010,
        "actors": ["Leonardo DiCaprio", "Joseph Gordon-Levitt"],
        "imdb_rating": 8.8,
        "rotten_tomatoes_rating": 87,
        "film_locations": ["Los Angeles", "London"]
    }
}
response = requests.post(url, json=data)
if response.status_code == 201:
    print("Inventory item created successfully:", response.json())
else:
    print("Error:", response.status_code, response.json())
```

**Payload Details**:
- `name`: The item’s name (e.g., "Inception").
- `type`: The Name of an existing `InventoryType` (e.g., 1 for "Movie").
- `language`: The Name of an existing `InventoryLanguage` (e.g., 1 for "English").
- `tags`: A list of `InventoryTag` IDs (empty list `[]` is used for simplicity; include IDs like `[1, 2]` if tags exist).
- `metadata`: A JSON object with:
  - `year`: Integer (e.g., 2010 for the release year).
  - `actors`: List of strings (e.g., ["Leonardo DiCaprio", "Joseph Gordon-Levitt"]).
  - `imdb_rating`: Float (e.g., 8.8 for 8.8/10).
  - `rotten_tomatoes_rating`: Integer (e.g., 87 for 87%).


### Step 4: Test the Request
To test the `POST` request:
1. Start the Django development server:
   ```bash
   python manage.py runserver
   ```
2. Ensure `InventoryType` and `InventoryLanguage` objects exist in the database (create them using the shell commands in Step 2 if necessary).
3. Send the `POST` request using `curl` or the Python script provided in Step 3.
4. Verify the response. A successful response (`201 Created`) will resemble:
   ```json
   {
       "id": 1,
       "name": "Inception",
       "type": {"id": 1, "name": "Movie"},
       "language": {"id": 1, "name": "English"},
       "tags": [],
       "metadata": {
           "year": 2010,
           "actors": ["Leonardo DiCaprio", "Joseph Gordon-Levitt"],
           "imdb_rating": 8.8,
           "rotten_tomatoes_rating": 87,
           "film_locations": ["Los Angeles", "London"]
       }
   }
   ```
5. Confirm the item was created using the Django admin (`http://localhost:8000/admin/inventory/inventory/`) or shell:
   ```python
   from interview.inventory.models import Inventory
   Inventory.objects.all()  # Displays the created item
   ```