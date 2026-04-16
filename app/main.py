from fastapi import FastAPI, HTTPException
import socket
from faker import Faker
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
fake = Faker()

origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

container_id = socket.gethostname()

MOCK_DATA = [
    {
        "id": 1,
        "title": "Título 1",
        "description": "Descripción para título 1.",
        "image_url": "https://picsum.photos/seed/1/200/300"
    },
    {
        "id": 2,
        "title": "Título 2",
        "description": "Descripción para título 2.",
        "image_url": "https://picsum.photos/seed/2/200/300"
    },
    {
        "id": 3,
        "title": "Título 3",
        "description": "Descripción para título 3.",
        "image_url": "https://picsum.photos/seed/3/200/300"
    },
    {
        "id": 4,
        "title": "Título 4",
        "description": "Descripción para título 4.",
        "image_url": "https://picsum.photos/seed/4/200/300"
    },
    {
        "id": 5,
        "title": "Título 5",
        "description": "Descripción para título 5.",
        "image_url": "https://picsum.photos/seed/5/200/300"
    },
    {
        "id": 6,
        "title": "Título 6",
        "description": "Descripción para título 6.",
        "image_url": "https://picsum.photos/seed/6/200/300"
    },
    {
        "id": 7,
        "title": "Título 7",
        "description": "Descripción para título 7.",
        "image_url": "https://picsum.photos/seed/4/200/300"
    },
    {
        "id": 8,
        "title": "Título 8",
        "description": "Descripción para título 8.",
        "image_url": "https://picsum.photos/seed/8/200/300"
    },
    {
        "id": 9,
        "title": "Título 9",
        "description": "Descripción para título 9.",
        "image_url": "https://picsum.photos/seed/9/200/300"
    },
    {
        "id": 10,
        "title": "Título 10",
        "description": "Descripción para título 10.",
        "image_url": "https://picsum.photos/seed/10/200/300"
    },
    {
        "id": 11,
        "title": "Título 11",
        "description": "Descripción para título 11.",
        "image_url": "https://picsum.photos/seed/11/200/300"
    },
    {
        "id": 12,
        "title": "Título 12",
        "description": "Descripción para título 12.",
        "image_url": "https://picsum.photos/seed/12/200/300"
    }
] 

@app.get("/")
async def read_root():
    return {
        "Hello": "World",
        "container_id": container_id
    }

@app.get("/items/")
async def read_items():
    return {
        "data": MOCK_DATA,
        "container_id": container_id
    }

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    item = next((item for item in MOCK_DATA if item["id"] == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return {
        **item,
        "container_id": container_id
    }

