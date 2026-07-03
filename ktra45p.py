from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from datetime import datetime

app = FastAPI()

flights_db = [
    {
        "id": 1,
        "flight_number": "VN-213",
        "destination": "Da Nang",
        "available_seats": 45,
        "status": "scheduled"
    },
    {
        "id": 2,
        "flight_number": "VJ-122",
        "destination": "Phu Quoc",
        "available_seats": 12,
        "status": "scheduled"
    }
]


class FlightCreate(BaseModel):
    flight_number: str = Field(..., min_length=5, max_length=10)
    destination: str = Field(..., min_length=1)
    available_seats: int = Field(..., ge=1)


@app.get("/flights")
async def get_flights(status: str = None):
    result = []

    for flight in flights_db:
        if status != None and flight["status"] != status:
            continue

        result.append(flight)

    return {
        "statusCode": 200,
        "message": "Lấy danh sách chuyến bay thành công!",
        "data": result,
        "error": None,
        "path": "/flights"
    }


@app.post("/flights", status_code=201)
async def create_flight(flight: FlightCreate):
    for item in flights_db:
        if item["flight_number"] == flight.flight_number:
            raise HTTPException(
                status_code=400,
                detail={
                    "statusCode": 400,
                    "message": "Lỗi: Số hiệu chuyến bay này đã tồn tại trên hệ thống điều hành!",
                    "data": None,
                    "error": "Bad Request",
                    "path": "/flights"
                }
            )

    new_flight = {
        "id": len(flights_db) + 1,
        "flight_number": flight.flight_number,
        "destination": flight.destination,
        "available_seats": flight.available_seats,
        "status": "scheduled",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    flights_db.append(new_flight)

    return {
        "statusCode": 201,
        "message": "Khởi tạo chuyến bay mới thành công!",
        "data": new_flight,
        "error": None,
        "path": "/flights"
    }


@app.delete("/flights/{flight_id}")
async def delete_flight(flight_id: int):
    for flight in flights_db:
        if flight["id"] == flight_id:
            flights_db.remove(flight)

            return {
                "statusCode": 200,
                "message": "Xóa chuyến bay thành công!",
                "data": flight,
                "error": None,
                "path": f"/flights/{flight_id}"
            }

    raise HTTPException(
        status_code=404,
        detail={
            "statusCode": 404,
            "message": "Không tìm thấy chuyến bay!",
            "data": None,
            "error": "Not Found",
            "path": f"/flights/{flight_id}"
        }
    )